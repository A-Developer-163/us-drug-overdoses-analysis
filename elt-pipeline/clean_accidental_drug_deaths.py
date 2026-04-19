#!/usr/bin/env python3
"""
Clean and transform Accidental Drug Deaths dataset.

This script processes raw accidental drug deaths data from Connecticut,
including standardizing demographics, locations, drug information, and
exporting a cleaned CSV file.

Environment Variables Required:
    - PROJECT_DIR: Project root directory
    - PATH_TO_DATASET: Path to input CSV file
    - PATH_TO_US_LOCATION_VALIDATION_DATASET: Path to US location validation data
    - CSV_LOCATION_EXPORT_PATH: Path to output directory for cleaned CSV

Usage:
    python clean_accidental_drug_deaths.py [--input PATH] [--output PATH]
"""

import argparse
import logging
import os
import re
import sys
import warnings
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from dotenv import load_dotenv
from rich.console import Console
from rich.logging import RichHandler

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from utils.mapping_values.clean_location_mapping import (
    CITY_MAP,
    COUNTY_MAP,
    LOCATION_MAP,
    STATE_MAP,
)
from utils.mapping_values.clean_other_sig_conditions import (
    OTHER_CONDITIONS_MAP,
)
from utils.mapping_values.clean_people_data_mapping import (
    ETHNICITY_MAP,
    RACE_MAP,
    SEX_MAP,
)
from utils.state_county_city_validator import StateCountyCityValidator

warnings.simplefilter(action="ignore", category=FutureWarning)

# Configure logging
console = Console()
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(console=console, rich_tracebacks=True)],
)
logger = logging.getLogger(__name__)


def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Clean and transform Accidental Drug Deaths dataset"
    )
    parser.add_argument(
        "--input",
        "-i",
        type=str,
        help="Path to input CSV file (overrides env var PATH_TO_DATASET)",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=str,
        help="Path to output directory (overrides env var CSV_LOCATION_EXPORT_PATH)",
    )
    parser.add_argument(
        "--validation-data",
        "-v",
        type=str,
        help="Path to US location validation dataset (overrides PATH_TO_US_LOCATION_VALIDATION_DATASET)",
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip location validation step",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )
    return parser.parse_args()


def get_city_from_geo_location(location_str: Any) -> Any:
    """Extract city from geo location string.

    Args:
        location_str: Geo location string in format "City, State"

    Returns:
        City name or np.nan if not found
    """
    if pd.isna(location_str) or not isinstance(location_str, str):
        return np.nan
    if not location_str or "," not in location_str:
        return np.nan
    location_str_parts = location_str.split(",")
    city = location_str_parts[0].strip()
    return city if city else np.nan


def get_state_from_geo_location(location_str: Any) -> Any:
    """Extract state from geo location string.

    Args:
        location_str: Geo location string in format "City, State"

    Returns:
        State code or np.nan if not found
    """
    if pd.isna(location_str) or not isinstance(location_str, str):
        return np.nan
    if not location_str or "," not in location_str:
        return np.nan

    parts = location_str.split(",")
    state_part = parts[1].strip()

    if not state_part:
        return np.nan

    state = state_part.split()[0]
    return state if state else np.nan


def load_dataset(path: str) -> pd.DataFrame:
    """Load the accidental drug deaths dataset.

    Args:
        path: Path to CSV file

    Returns:
        DataFrame containing the raw data
    """
    logger.info(f"Loading dataset from {path}")
    df = pd.read_csv(path)
    logger.info(f"Loaded {len(df)} rows, {len(df.columns)} columns")
    return df


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names to lowercase snake_case.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with normalized column names
    """
    logger.info("Normalizing column names")
    df = df.rename(columns=lambda c: c.strip().replace(" ", "_").replace("($)", "").lower())
    return df


def convert_column_types(df: pd.DataFrame) -> pd.DataFrame:
    """Convert columns to appropriate data types.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with converted column types
    """
    logger.info("Converting column types")

    # String columns
    str_cols = [
        "sex",
        "race",
        "ethnicity",
        "residence_city",
        "residence_county",
        "residence_state",
        "injury_city",
        "injury_county",
        "injury_state",
        "injury_place",
        "description_of_injury",
        "death_city",
        "death_county",
        "death_state",
        "location",
        "location_if_other",
        "cause_of_death",
        "manner_of_death",
        "other_significant_conditions",
        "heroin",
        "heroin_death_certificate_(dc)",
        "cocaine",
        "fentanyl",
        "fentanyl_analogue",
        "oxycodone",
        "oxymorphone",
        "ethanol",
        "hydrocodone",
        "benzodiazepine",
        "methadone",
        "meth/amphetamine",
        "amphet",
        "tramad",
        "hydromorphone",
        "morphine_(not_heroin)",
        "xylazine",
        "gabapentin",
        "opiate_nos",
        "heroin/morph/codeine",
        "other_opioid",
        "any_opioid",
        "other",
        "residencecitygeo",
        "injurycitygeo",
        "deathcitygeo",
    ]

    for col in str_cols:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str)

    # Date column
    if "date" in df.columns:
        logger.info("Converting date column to datetime")
        df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y", errors="coerce")

    return df


def enrich_ethnicity_from_race(df: pd.DataFrame) -> pd.DataFrame:
    """Add ethnicity values from race column.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with enriched ethnicity column
    """
    logger.info("Enriching ethnicity from race column")

    # Ensure columns exist
    if "race" not in df.columns or "ethnicity" not in df.columns:
        return df

    # Fill NaN with empty string for comparison
    df["race"] = df["race"].fillna("")
    df["ethnicity"] = df["ethnicity"].fillna("")

    # Add ethnicity values from race
    ethnicity_mappings = {
        "Haitian": "Haitian",
        "Chinese": "Chinese",
        "Korean": "Korean",
        "Japanese": "Japanese",
    }

    for race_val, ethnicity_val in ethnicity_mappings.items():
        mask = df["race"] == race_val
        df.loc[mask, "ethnicity"] = ethnicity_val

    # Standardize null values
    df.loc[df["ethnicity"] == "nan", "ethnicity"] = None
    df.loc[df["ethnicity"] == "n", "ethnicity"] = None
    df.loc[df["ethnicity"] == "", "ethnicity"] = None

    return df


def clean_people_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize people-related columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned people columns
    """
    logger.info("Cleaning people columns (sex, race, ethnicity)")

    people_cols = ["race", "ethnicity", "sex"]
    people_clean_maps = [RACE_MAP, ETHNICITY_MAP, SEX_MAP]

    for col, clean_map in zip(people_cols, people_clean_maps):
        if col in df.columns:
            df[col] = (
                df[col]
                .fillna("")
                .astype(str)
                .str.strip()
                .replace(clean_map)
                .str.title()
            )

    return df


def clean_location_column(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the location column.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned location column
    """
    logger.info("Cleaning location column")

    if "location" in df.columns:
        df["location"] = (
            df["location"]
            .fillna("")
            .astype(str)
            .replace(LOCATION_MAP)
            .str.title()
            .str.strip()
        )

    return df


def fill_missing_location_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing city/state data from geo location columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with filled location data
    """
    logger.info("Filling missing location data from geo columns")

    # Fix empty state values
    if "residence_state" in df.columns:
        df["residence_state"] = df["residence_state"].replace("", "CT")

    # Process geo location columns
    city_col_list = ["residence_city", "injury_city", "death_city"]
    state_col_list = ["residence_state", "injury_state", "death_state"]
    source_col_list = ["residencecitygeo", "injurycitygeo", "deathcitygeo"]

    # Remove geo location data formatting
    for col in source_col_list:
        if col in df.columns:
            # First fill NaN, then convert to string, then split
            df[col] = (
                df[col]
                .fillna("")
                .astype(str)
                .str.split("(")
                .str[0]
                .str.strip()
            )

    # Fill missing cities
    for idx, col in enumerate(city_col_list):
        if col not in df.columns or source_col_list[idx] not in df.columns:
            continue
        mask = df[col].isna() | df[col].eq("")
        # Extract values, apply function, then assign back
        extracted_values = df.loc[mask, source_col_list[idx]].apply(
            get_city_from_geo_location
        )
        # Use a temporary approach to avoid dtype issues
        for i, (idx_val, val) in enumerate(extracted_values.items()):
            if pd.notna(val):
                df.at[idx_val, col] = val

    # Fill missing states
    for idx, col in enumerate(state_col_list):
        if col not in df.columns or source_col_list[idx] not in df.columns:
            continue
        mask = df[col].isna() | df[col].eq("")
        # Extract values, apply function, then assign back
        extracted_values = df.loc[mask, source_col_list[idx]].apply(
            get_state_from_geo_location
        )
        # Use a temporary approach to avoid dtype issues
        for i, (idx_val, val) in enumerate(extracted_values.items()):
            if pd.notna(val):
                df.at[idx_val, col] = val

    return df


def clean_location_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize all location columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned location columns
    """
    logger.info("Cleaning location columns")

    location_cols = [
        "residence_city",
        "residence_county",
        "residence_state",
        "injury_city",
        "injury_county",
        "injury_state",
        "death_city",
        "death_county",
        "death_state",
    ]

    location_clean_maps = [CITY_MAP, COUNTY_MAP, STATE_MAP]

    for idx, col in enumerate(location_cols):
        if col not in df.columns:
            continue
        map_idx = idx % 3

        # Handle NaN values before string operations
        # Step 1: Fill NaN with empty string
        df[col] = df[col].fillna("")

        # Step 2: Convert to string (handles any non-string values)
        df[col] = df[col].astype(str)

        # Step 3: Apply mapping replacement
        df[col] = df[col].replace(location_clean_maps[map_idx])

        # Step 4: Apply string transformations
        df[col] = df[col].str.upper().str.strip()

        # Step 5: Convert empty strings back to NaN for consistency
        df[col] = df[col].replace("", np.nan)

    return df


def validate_location_data(
    df: pd.DataFrame, validation_data_path: str, skip: bool = False
) -> pd.DataFrame:
    """Validate location data against US locations dataset.

    Args:
        df: Input DataFrame
        validation_data_path: Path to validation dataset
        skip: If True, skip validation

    Returns:
        DataFrame (validation logs results but doesn't filter)
    """
    if skip:
        logger.info("Skipping location validation")
        return df

    logger.info("Validating location data")

    val_col_names = {"state": "State Code", "county": "County Name", "city": "City Name"}

    location_sets = [
        (
            "residence",
            {
                "state": "residence_state",
                "county": "residence_county",
                "city": "residence_city",
            },
        ),
        (
            "injury",
            {
                "state": "injury_state",
                "county": "injury_county",
                "city": "injury_city",
            },
        ),
        (
            "death",
            {
                "state": "death_state",
                "county": "death_county",
                "city": "death_city",
            },
        ),
    ]

    for name, col_names in location_sets:
        logger.info(f"Validating {name} location data")
        validator = StateCountyCityValidator(
            df=df,
            col_names=col_names,
            val_col_names=val_col_names,
            file_path=validation_data_path,
            case="upper",
        )
        validator.validate()
        validator.display_validation_counts("invalid")

    return df


def clean_death_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean death-related columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned death columns
    """
    logger.info("Cleaning death columns")

    if "cause_of_death" in df.columns:
        df["cause_of_death"] = (
            df["cause_of_death"]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.title()
        )
    if "other_significant_conditions" in df.columns:
        df["other_significant_conditions"] = (
            df["other_significant_conditions"]
            .fillna("")
            .astype(str)
            .replace(OTHER_CONDITIONS_MAP)
            .str.title()
            .str.strip()
        )

    return df


def get_drugs_map() -> dict:
    """Get the drug standardization mapping.

    Returns:
        Dictionary mapping various drug indicators to 'Y' or 'N'
    """
    return {
        # Y variants
        "Y": "Y",
        "y": "Y",
        "yes": "Y",
        "YES": "Y",
        "Yes": "Y",
        "1": "Y",
        "True": "Y",
        "true": "Y",
        "TRUE": "Y",
        "staphylococcus aureus": "Y",
        # N variants
        "N": "N",
        "n": "N",
        "no": "N",
        "NO": "N",
        "No": "N",
        "0": "N",
        "False": "N",
        "false": "N",
        "FALSE": "N",
    }


def clean_drug_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize drug-related columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned drug columns
    """
    logger.info("Cleaning drug columns")

    drug_cols = [
        "heroin",
        "heroin_death_certificate_(dc)",
        "cocaine",
        "fentanyl",
        "fentanyl_analogue",
        "oxycodone",
        "oxymorphone",
        "ethanol",
        "hydrocodone",
        "benzodiazepine",
        "methadone",
        "meth/amphetamine",
        "amphet",
        "tramad",
        "hydromorphone",
        "morphine_(not_heroin)",
        "xylazine",
        "gabapentin",
        "opiate_nos",
        "heroin/morph/codeine",
    ]

    DRUGS_MAP = get_drugs_map()

    for col in drug_cols:
        if col in df.columns:
            df[col] = df[col].replace([np.nan, "nan", ""], "N").replace(DRUGS_MAP)

    return df


def extract_named_drugs(df: pd.DataFrame) -> pd.DataFrame:
    """Extract additional drug columns from 'any_opioid' and 'other' columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with additional drug columns
    """
    logger.info("Extracting named drugs")

    NAMED_DRUGS_MAP = {
        # Y variants
        "Y": "Y",
        "y": "Y",
        "yes": "Y",
        "YES": "Y",
        "Yes": "Y",
        # N variants
        "N": "N",
        "n": "N",
        "no": "N",
        "NO": "N",
        "No": "N",
    }

    named_drug_cols = [col for col in ["any_opioid", "other"] if col in df.columns]

    if not named_drug_cols:
        logger.info("No named drug columns found, skipping extraction")
        return df

    # Standardize the values
    for col in named_drug_cols:
        df[col] = (
            df[col].fillna("").astype(str).str.strip().replace(NAMED_DRUGS_MAP).str.lower()
        )

    # Extract unique drugs
    unique_drugs = (
        df[named_drug_cols]
        .stack()
        .str.split(",")
        .explode()
        .str.strip()
        .loc[lambda x: x != ""]
        .loc[lambda x: x != "nan"]
        .dropna()
        .unique()
        .tolist()
    )

    # Filter out Y/N values
    unique_drugs = [d for d in unique_drugs if d.lower() not in ["y", "n"]]

    logger.info(f"Found {len(unique_drugs)} unique named drugs")

    if not unique_drugs:
        return df

    # Create new columns for each drug
    combined_text = df[named_drug_cols].fillna("").apply(lambda x: " ".join(x), axis=1)
    new_drug_data = {}

    for drug in unique_drugs:
        pattern = r"\b" + re.escape(drug) + r"\b"
        mask = combined_text.str.contains(pattern, na=False, regex=True)
        new_drug_data[drug] = np.where(mask, "Y", "N")

    # Add new columns to DataFrame
    df_new_cols = pd.DataFrame(new_drug_data, index=df.index)
    df = pd.concat([df, df_new_cols], axis=1)

    return df


def drop_unnecessary_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Drop columns that are not needed in the final dataset.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with unnecessary columns dropped
    """
    logger.info("Dropping unnecessary columns")

    cols_to_drop = [
        "manner_of_death",
        "location",
        "location_if_other",
        "any_opioid",
        "other_opioid",
        "residencecitygeo",
        "injurycitygeo",
        "deathcitygeo",
        "other",
    ]

    existing_cols_to_drop = [col for col in cols_to_drop if col in df.columns]
    df = df.drop(existing_cols_to_drop, axis=1)

    logger.info(f"Dropped {len(existing_cols_to_drop)} columns")

    return df


def finalize_null_values(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize all null values to Python None.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with standardized null values
    """
    logger.info("Standardizing null values")

    # Convert age to numeric
    df["age"] = pd.to_numeric(df["age"], errors="coerce")

    # Standardize null-like patterns
    pat = re.compile(r"^\s*$|^nan$|^null$", flags=re.IGNORECASE)
    df = df.replace(pat, None, regex=True)

    # Replace "Unknown" with None
    df = df.replace("Unknown", None)

    return df


def export_cleaned_data(df: pd.DataFrame, output_path: str) -> str:
    """Export cleaned DataFrame to CSV.

    Args:
        df: Cleaned DataFrame
        output_path: Directory path for output file

    Returns:
        Full path to exported file
    """
    logger.info("Exporting cleaned data")

    output_dir = Path(output_path)
    output_dir.mkdir(parents=True, exist_ok=True)

    csv_name = "cleaned_accidental_drug_related_deaths_2012-2024.csv"
    full_path = output_dir / csv_name

    df.to_csv(full_path, index=False)
    logger.info(f"Exported to {full_path}")

    return str(full_path)


def main() -> int:
    """Main entry point for the script."""
    args = parse_arguments()

    if args.verbose:
        logger.setLevel(logging.DEBUG)

    # Load environment variables
    load_dotenv()

    # Get paths from args or environment
    input_path = args.input or os.environ.get("PATH_TO_DATASET")
    output_path = args.output or os.environ.get("CSV_LOCATION_EXPORT_PATH", "data/output")
    validation_path = args.validation_data or os.environ.get(
        "PATH_TO_US_LOCATION_VALIDATION_DATASET"
    )

    # Validate required paths
    if not input_path:
        logger.error("Input path not specified. Use --input or set PATH_TO_DATASET env var")
        return 1

    if not Path(input_path).exists():
        logger.error(f"Input file not found: {input_path}")
        return 1

    if not args.skip_validation and not validation_path:
        logger.warning(
            "Validation path not specified. Skipping validation. "
            "Use --validation-data or set PATH_TO_US_LOCATION_VALIDATION_DATASET env var"
        )
        args.skip_validation = True

    try:
        # Load and process data
        df = load_dataset(input_path)
        df = normalize_column_names(df)
        df = convert_column_types(df)

        # Clean people data
        df = enrich_ethnicity_from_race(df)
        df = clean_people_columns(df)

        # Clean location data
        df = clean_location_column(df)
        df = fill_missing_location_data(df)
        df = clean_location_columns(df)

        # Validate locations
        if not args.skip_validation:
            df = validate_location_data(df, validation_path, skip=False)

        # Clean death data
        df = clean_death_columns(df)

        # Clean drug data
        df = clean_drug_columns(df)
        df = extract_named_drugs(df)

        # Final cleanup
        df = drop_unnecessary_columns(df)
        df = finalize_null_values(df)

        # Export
        output_file = export_cleaned_data(df, output_path)

        logger.info(f"Successfully processed {len(df)} rows")
        logger.info(f"Output saved to: {output_file}")

        return 0

    except Exception as e:
        logger.error(f"Error processing data: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
