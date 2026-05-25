#!/usr/bin/env python3
"""
Import cleaned accidental drug deaths data into MySQL database.

This script loads the cleaned CSV data into the normalized MySQL database
schema using a truncate + replace strategy with metadata tracking.

Environment Variables Required:
    - DB_HOST: Database host
    - DB_PORT: Database port
    - DB_USER: Database user
    - DB_PASSWORD: Database password
    - DB_NAME: Database name
    - CSV_LOCATION_EXPORT_PATH: Path to cleaned CSV file

Usage:
    python utils/import_to_database.py
"""

import logging
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import mysql.connector
from mysql.connector import Error as MySQLError
from dotenv import load_dotenv
import pandas as pd
from rich.console import Console
from rich.logging import RichHandler
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskID

# Load environment variables
load_dotenv()

# Setup logging
console = Console()
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(console=console, rich_tracebacks=True)]
)
logger = logging.getLogger(__name__)


class DatabaseImporter:
    """Import cleaned drug deaths data into MySQL."""

    # Constants
    MAX_LOCATION_NAME_LENGTH = 120
    MAX_DEMOGRAPHIC_NAME_LENGTH = 50
    MAX_DESCRIPTION_LENGTH = 10000
    MAX_CAUSE_OF_DEATH_LENGTH = 255
    DEFAULT_SEX = 'Unknown'

    # CSV column name for substances (Y/N indicators)
    SUBSTANCE_COLUMNS = [
        'heroin', 'cocaine', 'fentanyl', 'fentanyl_analogue', 'oxycodone',
        'oxymorphone', 'ethanol', 'hydrocodone', 'benzodiazepine', 'methadone',
        'meth/amphetamine', 'amphet', 'tramad', 'hydromorphone',
        'morphine_(not_heroin)', 'xylazine', 'gabapentin', 'opiate_nos',
        'heroin/morph/codeine', 'bupren', 'codeine', 'mdma', 'buprenorphine',
        'pcp', 'ketamine', 'mitragynine', 'others'
    ]

    # Normalize substance names to database values
    SUBSTANCE_MAPPING = {
        'heroin': 'Heroin',
        'cocaine': 'Cocaine',
        'fentanyl': 'Fentanyl',
        'fentanyl_analogue': 'Fentanyl Analogue',
        'oxycodone': 'Oxycodone',
        'oxymorphone': 'Oxymorphone',
        'ethanol': 'Ethanol',
        'hydrocodone': 'Hydrocodone',
        'benzodiazepine': 'Benzodiazepine',
        'methadone': 'Methadone',
        'meth/amphetamine': 'Methamphetamine/Amphetamine',
        'amphet': 'Amphetamine',
        'tramad': 'Tramadol',
        'hydromorphone': 'Hydromorphone',
        'morphine_(not_heroin)': 'Morphine (not heroin)',
        'xylazine': 'Xylazine',
        'gabapentin': 'Gabapentin',
        'opiate_nos': 'Opiate NOS',
        'heroin/morph/codeine': 'Heroin/Morphine/Codeine',
        'bupren': 'Buprenorphine',
        'codeine': 'Codeine',
        'mdma': 'MDMA',
        'buprenorphine': 'Buprenorphine',
        'pcp': 'PCP',
        'ketamine': 'Ketamine',
        'mitragynine': 'Mitragynine',
        'others': 'Other'
    }

    def __init__(self):
        """Initialize database connection and configuration."""
        self.db_config = {
            'host': os.getenv('DB_HOST', 'localhost'),
            'port': int(os.getenv('DB_PORT', 3306)),
            'user': os.getenv('DB_USER', 'druguser'),
            'password': os.getenv('DB_PASSWORD'),
            'database': os.getenv('DB_NAME', 'accidental_drug_db'),
            'charset': 'utf8mb4',
            'use_unicode': True
        }
        self.connection = None
        self.cursor = None

        # Get paths from environment
        self.csv_dir = Path(os.getenv('CSV_LOCATION_EXPORT_PATH', './data/output'))
        self.csv_file = self.csv_dir / 'cleaned_accidental_drug_related_deaths_2012-2024.csv'

        # Cache for lookup table IDs
        self.lookups: Dict[str, Dict[str, int]] = {
            'races': {},
            'ethnicities': {},
            'substances': {},
            'date_types': {},
            'states': {},
            'counties': {},
            'cities': {}
        }

    def connect(self) -> bool:
        """Establish database connection."""
        try:
            logger.info(f"Connecting to MySQL at {self.db_config['host']}:{self.db_config['port']}...")
            self.connection = mysql.connector.connect(**self.db_config)
            self.cursor = self.connection.cursor()
            logger.info("✅ Database connection established")
            return True
        except MySQLError as e:
            logger.error(f"❌ Database connection failed: {e}")
            return False

    def close(self):
        """Close database connection."""
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.info("Database connection closed")

    def load_lookup_tables(self):
        """Load all lookup tables into memory for fast ID resolution."""
        logger.info("Loading lookup tables...")

        # Load races
        self.cursor.execute("SELECT race_id, race_name FROM races")
        self.lookups['races'] = {name: id for id, name in self.cursor.fetchall()}

        # Load ethnicities
        self.cursor.execute("SELECT ethnicity_id, ethnicity_name FROM ethnicities")
        self.lookups['ethnicities'] = {name: id for id, name in self.cursor.fetchall()}

        # Load substances
        self.cursor.execute("SELECT substance_id, substance_name FROM substances")
        self.lookups['substances'] = {name: id for id, name in self.cursor.fetchall()}

        # Load date types
        self.cursor.execute("SELECT date_type_id, type_name FROM date_types")
        self.lookups['date_types'] = {name: id for id, name in self.cursor.fetchall()}

        # Load states
        self.cursor.execute("SELECT state_id, state_code FROM states")
        self.lookups['states'] = {code: id for id, code in self.cursor.fetchall()}

        # Load counties with state mapping
        self.cursor.execute("""
            SELECT c.county_id, c.county_name, s.state_code
            FROM counties c
            JOIN states s ON c.state_id = s.state_id
        """)
        for county_id, county_name, state_code in self.cursor.fetchall():
            key = f"{state_code}:{county_name}"
            self.lookups['counties'][key] = county_id

        # Load cities with state mapping
        self.cursor.execute("""
            SELECT ci.city_id, ci.city_name, s.state_code
            FROM cities ci
            JOIN states s ON ci.state_id = s.state_id
        """)
        for city_id, city_name, state_code in self.cursor.fetchall():
            key = f"{state_code}:{city_name}"
            self.lookups['cities'][key] = city_id

        logger.info(f"✅ Loaded lookup tables: {sum(len(v) for v in self.lookups.values())} entries")

    def get_or_create_lookup(self, table: str, name: str, create_sql: str) -> int:
        """Get existing lookup ID or create new entry."""
        cache = self.lookups[table]

        if name in cache:
            return cache[name]

        # Create new entry
        self.cursor.execute(create_sql, (name,))
        self.connection.commit()
        new_id = self.cursor.lastrowid
        cache[name] = new_id
        return new_id

    def truncate_tables(self):
        """Truncate fact tables before loading (truncate + replace strategy)."""
        logger.info("Truncating fact tables...")

        tables = [
            'fatality_locations',
            'fatality_substances',
            'drug_fatalities'
        ]

        for table in tables:
            # Disable foreign key checks
            self.cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            self.cursor.execute(f"TRUNCATE TABLE {table}")
            self.cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
            logger.info(f"  ✓ Truncated {table}")

        self.connection.commit()
        logger.info("✅ Fact tables truncated")

    def read_csv(self) -> pd.DataFrame:
        """Read cleaned CSV file."""
        if not self.csv_file.exists():
            raise FileNotFoundError(f"CSV file not found: {self.csv_file}")

        logger.info(f"Reading CSV: {self.csv_file}")
        df = pd.read_csv(self.csv_file, low_memory=False)
        logger.info(f"✅ Loaded {len(df):,} rows from CSV")

        return df

    def parse_date(self, date_str: str) -> Optional[str]:
        """Parse date string to YYYY-MM-DD format."""
        if pd.isna(date_str) or not date_str:
            return None

        # Try parsing with pandas
        try:
            parsed = pd.to_datetime(date_str, errors='coerce')
            if pd.notna(parsed):
                return parsed.strftime('%Y-%m-%d')
        except Exception:
            pass

        return None

    def normalize_sex(self, sex: str) -> str:
        """Normalize sex values to database ENUM."""
        if pd.isna(sex):
            return self.DEFAULT_SEX

        sex_map = {
            'M': 'Male',
            'Male': 'Male',
            'F': 'Female',
            'Female': 'Female',
            'O': 'Other',
            'Other': 'Other'
        }

        return sex_map.get(str(sex).strip(), self.DEFAULT_SEX)

    def truncate_string(self, value: str, max_length: int) -> str:
        """Truncate string to max_length if needed."""
        if not value:
            return value
        return str(value)[:max_length] if len(str(value)) > max_length else value

    def get_location_id(self, location_type: str, city: str, county: str, state: str) -> Optional[int]:
        """Get city or county ID for location."""
        if pd.isna(state) or not state:
            return None

        state_code = self.truncate_string(str(state).strip().upper(), 2)

        # Get or create state
        state_id = self.lookups['states'].get(state_code)
        if not state_id:
            state_id = self.get_or_create_lookup(
                'states',
                state_code,
                "INSERT INTO states (state_code) VALUES (%s)"
            )

        # Try city first
        if not pd.isna(city) and city:
            city_name = self.truncate_string(str(city).strip().title(), self.MAX_LOCATION_NAME_LENGTH)
            city_key = f"{state_code}:{city_name}"
            if city_key not in self.lookups['cities']:
                # Create new city
                self.cursor.execute(
                    "INSERT INTO cities (state_id, city_name) VALUES (%s, %s)",
                    (state_id, city_name)
                )
                self.connection.commit()
                new_id = self.cursor.lastrowid
                self.lookups['cities'][city_key] = new_id
            return self.lookups['cities'][city_key]

        # Fall back to county
        if not pd.isna(county) and county:
            county_name = self.truncate_string(str(county).strip().title(), self.MAX_LOCATION_NAME_LENGTH)
            county_key = f"{state_code}:{county_name}"
            if county_key not in self.lookups['counties']:
                # Create new county
                self.cursor.execute(
                    "INSERT INTO counties (state_id, county_name) VALUES (%s, %s)",
                    (state_id, county_name)
                )
                self.connection.commit()
                new_id = self.cursor.lastrowid
                self.lookups['counties'][county_key] = new_id
            return self.lookups['counties'][county_key]

        return None

    def import_fatalities(self, df: pd.DataFrame) -> int:
        """Import fatality records."""
        logger.info("Importing drug fatalities...")

        # Get date type ID for "Date of death"
        date_type_id = self.lookups['date_types'].get('Date of death')

        if not date_type_id:
            # Create the date type entry
            self.cursor.execute("INSERT INTO date_types (type_name) VALUES (%s)", ('Date of death',))
            self.connection.commit()
            date_type_id = self.cursor.lastrowid
            self.lookups['date_types']['Date of death'] = date_type_id
            logger.info("Created date type entry: 'Date of death'")

        insert_sql = """
            INSERT INTO drug_fatalities
            (age, race_id, ethnicity_id, sex, incident_date, date_type_id,
             description_of_injury, comorbidities, cause_of_death)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        batch_data = []
        imported = 0
        skipped = 0

        for _, row in df.iterrows():
            # Parse date
            incident_date = self.parse_date(row.get('date'))
            if not incident_date:
                skipped += 1
                continue

            # Get race ID (create if missing)
            race = row.get('race', '')
            race_id = None
            if not pd.isna(race) and race:
                race_name = self.truncate_string(str(race).strip(), self.MAX_DEMOGRAPHIC_NAME_LENGTH)
                if race_name and race_name not in self.lookups['races']:
                    self.cursor.execute("INSERT INTO races (race_name) VALUES (%s)", (race_name,))
                    self.connection.commit()
                    self.lookups['races'][race_name] = self.cursor.lastrowid
                race_id = self.lookups['races'].get(race_name)

            # Get ethnicity ID (create if missing)
            ethnicity = row.get('ethnicity', '')
            ethnicity_id = None
            if not pd.isna(ethnicity) and ethnicity:
                ethnicity_name = self.truncate_string(str(ethnicity).strip(), self.MAX_DEMOGRAPHIC_NAME_LENGTH)
                if ethnicity_name and ethnicity_name not in self.lookups['ethnicities']:
                    self.cursor.execute("INSERT INTO ethnicities (ethnicity_name) VALUES (%s)", (ethnicity_name,))
                    self.connection.commit()
                    self.lookups['ethnicities'][ethnicity_name] = self.cursor.lastrowid
                ethnicity_id = self.lookups['ethnicities'].get(ethnicity_name)

            # Normalize sex
            sex = self.normalize_sex(row.get('sex', self.DEFAULT_SEX))

            # Age
            age = row.get('age')
            if pd.isna(age):
                age = None
            else:
                try:
                    age = int(float(age))
                except (ValueError, TypeError):
                    age = None

            batch_data.append((
                age,
                race_id,
                ethnicity_id,
                sex,
                incident_date,
                date_type_id,
                self.truncate_string(row.get('description_of_injury') if not pd.isna(row.get('description_of_injury')) else None, self.MAX_DESCRIPTION_LENGTH),
                self.truncate_string(row.get('other_significant_conditions') if not pd.isna(row.get('other_significant_conditions')) else None, self.MAX_DESCRIPTION_LENGTH),
                self.truncate_string(row.get('cause_of_death') if not pd.isna(row.get('cause_of_death')) else None, self.MAX_CAUSE_OF_DEATH_LENGTH)
            ))

        # Batch insert
        if batch_data:
            self.cursor.executemany(insert_sql, batch_data)
            imported = self.cursor.rowcount
            self.connection.commit()

        logger.info(f"✅ Imported {imported:,} fatalities (skipped {skipped:,} due to missing dates)")
        return imported

    def import_substances(self, df: pd.DataFrame) -> int:
        """Import substance associations for each fatality."""
        logger.info("Importing fatality substances...")

        # Get fatality IDs in order (assuming CSV order matches insert order)
        self.cursor.execute("SELECT fatality_id FROM drug_fatalities ORDER BY fatality_id")
        fatality_ids = [row[0] for row in self.cursor.fetchall()]

        if len(fatality_ids) != len(df):
            logger.warning(f"Fatality count mismatch: {len(fatality_ids)} in DB vs {len(df)} in CSV")
            # Align lengths
            min_len = min(len(fatality_ids), len(df))
            fatality_ids = fatality_ids[:min_len]
            df = df.iloc[:min_len]

        insert_sql = """
            INSERT INTO fatality_substances (fatality_id, substance_id)
            VALUES (%s, %s)
        """

        batch_data = []
        total_associations = 0

        for idx, (_, row) in enumerate(df.iterrows()):
            if idx >= len(fatality_ids):
                break

            fatality_id = fatality_ids[idx]

            # Check each substance column
            for substance_col in self.SUBSTANCE_COLUMNS:
                if substance_col not in row:
                    continue

                value = row.get(substance_col)
                if pd.isna(value):
                    continue

                # Check if Y (yes)
                if str(value).strip().upper() == 'Y':
                    substance_name = self.SUBSTANCE_MAPPING.get(substance_col)
                    if substance_name:
                        # Create substance if it doesn't exist
                        if substance_name not in self.lookups['substances']:
                            self.cursor.execute("INSERT INTO substances (substance_name) VALUES (%s)", (substance_name,))
                            self.connection.commit()
                            self.lookups['substances'][substance_name] = self.cursor.lastrowid
                        substance_id = self.lookups['substances'][substance_name]
                        batch_data.append((fatality_id, substance_id))
                        total_associations += 1

        # Batch insert
        if batch_data:
            self.cursor.executemany(insert_sql, batch_data)
            self.connection.commit()

        logger.info(f"✅ Imported {total_associations:,} substance associations")
        return total_associations

    def import_locations(self, df: pd.DataFrame) -> int:
        """Import location data for fatalities."""
        logger.info("Importing fatality locations...")

        # Get fatality IDs
        self.cursor.execute("SELECT fatality_id FROM drug_fatalities ORDER BY fatality_id")
        fatality_ids = [row[0] for row in self.cursor.fetchall()]

        if len(fatality_ids) != len(df):
            logger.warning(f"Fatality count mismatch: {len(fatality_ids)} in DB vs {len(df)} in CSV")
            min_len = min(len(fatality_ids), len(df))
            fatality_ids = fatality_ids[:min_len]
            df = df.iloc[:min_len]

        insert_sql = """
            INSERT INTO fatality_locations
            (fatality_id, residence_city_id, injury_city_id, death_city_id,
             residence_county_id, injury_county_id, death_county_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        batch_data = []
        imported = 0

        for idx, (_, row) in enumerate(df.iterrows()):
            if idx >= len(fatality_ids):
                break

            fatality_id = fatality_ids[idx]

            # Get location IDs
            residence_city = self.get_location_id(
                'residence', row.get('residence_city'), row.get('residence_county'), row.get('residence_state')
            )
            injury_city = self.get_location_id(
                'injury', row.get('injury_city'), row.get('injury_county'), row.get('injury_state')
            )
            death_city = self.get_location_id(
                'death', row.get('death_city'), row.get('death_county'), row.get('death_state')
            )

            # For counties, we need separate logic since get_location_id prioritizes cities
            residence_county = None
            if not pd.isna(row.get('residence_county')) and not pd.isna(row.get('residence_state')):
                state_code = str(row.get('residence_state')).strip().upper()[:2]
                county_name = self.truncate_string(str(row.get('residence_county')).strip().title(), self.MAX_LOCATION_NAME_LENGTH)
                county_key = f"{state_code}:{county_name}"
                residence_county = self.lookups['counties'].get(county_key)

            injury_county = None
            if not pd.isna(row.get('injury_county')) and not pd.isna(row.get('injury_state')):
                state_code = str(row.get('injury_state')).strip().upper()[:2]
                county_name = self.truncate_string(str(row.get('injury_county')).strip().title(), self.MAX_LOCATION_NAME_LENGTH)
                county_key = f"{state_code}:{county_name}"
                injury_county = self.lookups['counties'].get(county_key)

            death_county = None
            if not pd.isna(row.get('death_county')) and not pd.isna(row.get('death_state')):
                state_code = str(row.get('death_state')).strip().upper()[:2]
                county_name = self.truncate_string(str(row.get('death_county')).strip().title(), self.MAX_LOCATION_NAME_LENGTH)
                county_key = f"{state_code}:{county_name}"
                death_county = self.lookups['counties'].get(county_key)

            # Only add if we have at least one location
            if any([residence_city, injury_city, death_city, residence_county, injury_county, death_county]):
                batch_data.append((
                    fatality_id,
                    residence_city,
                    injury_city,
                    death_city,
                    residence_county,
                    injury_county,
                    death_county
                ))
                imported += 1

        # Batch insert
        if batch_data:
            self.cursor.executemany(insert_sql, batch_data)
            self.connection.commit()

        logger.info(f"✅ Imported location data for {imported:,} fatalities")
        return imported

    def record_metadata(self, stats: Dict[str, int]):
        """Record import metadata to log file."""
        logger.info("Recording import metadata...")

        # Read fetch metadata
        metadata_path = Path(os.getenv('DATA_DIR', './data')) / 'fetch_metadata.json'
        fetch_metadata = {}
        if metadata_path.exists():
            import json
            try:
                history = json.loads(metadata_path.read_text())
                if history:
                    fetch_metadata = history[-1]  # Get most recent fetch
            except json.JSONDecodeError:
                pass

        # Create metadata record
        import_metadata = {
            'import_timestamp': datetime.utcnow().isoformat(),
            'fetch_metadata': fetch_metadata,
            'import_stats': stats
        }

        # Write to log directory
        log_dir = Path(os.getenv('LOG_DIR', './logs'))
        log_dir.mkdir(parents=True, exist_ok=True)

        metadata_file = log_dir / 'import_metadata.json'
        import json

        # Update or create metadata file
        history = []
        if metadata_file.exists():
            try:
                history = json.loads(metadata_file.read_text())
            except json.JSONDecodeError:
                history = []

        history.append(import_metadata)

        # Keep only last 10 imports
        history = history[-10:]

        metadata_file.write_text(json.dumps(history, indent=2))
        logger.info("✅ Import metadata recorded to log file")

    def run(self) -> bool:
        """Execute full import pipeline."""
        try:
            # Connect to database
            if not self.connect():
                return False

            # Load lookup tables
            self.load_lookup_tables()

            # Read cleaned CSV
            df = self.read_csv()

            total_rows = len(df)
            stats = {'total_rows': total_rows}

            # Truncate existing data
            self.truncate_tables()

            # Import in order: fatalities -> substances -> locations
            fatalities_count = self.import_fatalities(df)
            stats['fatalities'] = fatalities_count

            substances_count = self.import_substances(df)
            stats['substances'] = substances_count

            locations_count = self.import_locations(df)
            stats['locations'] = locations_count

            # Record metadata
            self.record_metadata(stats)

            # Summary
            console.print("\n[green]✅ Import completed successfully![/green]")
            console.print(f"  Fatalities imported: {fatalities_count:,}")
            console.print(f"  Substance associations: {substances_count:,}")
            console.print(f"  Location records: {locations_count:,}")
            console.print(f"  Total CSV rows processed: {total_rows:,}")

            return True

        except Exception as e:
            logger.error(f"❌ Import failed: {e}", exc_info=True)
            return False

        finally:
            self.close()


def main():
    """Main entry point."""
    importer = DatabaseImporter()
    success = importer.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
