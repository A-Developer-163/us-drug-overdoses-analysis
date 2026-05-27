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
from utils.mapping_values.clean_drugs_mapping import DRUGS_MAP, NAMED_SUBSTANCES_MAP
from utils.mapping_values.clean_other_sig_conditions import (
    OTHER_CONDITIONS_MAP,
)
from utils.mapping_values.clean_people_data_mapping import (
    ETHNICITY_MAP,
    RACE_MAP,
    SEX_MAP,
)
from utils.mapping_values.columns import (
    AGE_COLUMN,
    ALL_STRING_COLUMNS,
    ALL_LOCATION_COLUMNS,
    CAUSE_OF_DEATH_COLUMN,
    CITY_COLUMNS,
    COUNTY_COLUMNS,
    COLUMNS_TO_DROP,
    DATE_COLUMN,
    DEATH_INFO_COLUMNS,
    DEMOGRAPHIC_COLUMNS,
    DESCRIPTION_OF_INJURY_COLUMN,
    DRUG_EXTRA_COLUMNS,
    ETHNICITY_COLUMN,
    GEO_COLUMNS,
    INJURY_STATE_COLUMN,
    LOCATION_COLUMN,
    LOCATION_IF_OTHER_COLUMN,
    OTHER_SIGNIFICANT_CONDITIONS_COLUMN,
    RACE_COLUMN,
    RESIDENCE_STATE_COLUMN,
    SEX_COLUMN,
    STATE_COLUMNS,
    SUBSTANCE_COLUMNS,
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


def apply_mapping_transform(
    df: pd.DataFrame,
    columns: list,
    mappings: list,
    case: str = "title",
    fill_value: str = ""
) -> pd.DataFrame:
    """Apply mapping transformation to columns.

    Generic function that applies the same transformation pattern:
    1. Fill NaN with fill_value
    2. Convert to string
    3. Strip whitespace
    4. Apply mapping
    5. Apply case transformation

    Args:
        df: Input DataFrame
        columns: List of column names to transform
        mappings: List of mapping dictionaries (one per column)
        case: "title" for Title Case, "upper" for UPPERCASE
        fill_value: Value to use for filling NaN

    Returns:
        DataFrame with transformed columns
    """
    for col, mapping in zip(columns, mappings):
        if col not in df.columns:
            continue

        df[col] = df[col].fillna(fill_value).astype(str).str.strip().replace(mapping)

        if case == "title":
            df[col] = df[col].str.title()
        elif case == "upper":
            df[col] = df[col].str.upper()

    return df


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

    for col in ALL_STRING_COLUMNS:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str)

    if DATE_COLUMN in df.columns:
        logger.info("Converting date column to datetime")
        df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], format="%m/%d/%Y", errors="coerce")

    return df


def enrich_ethnicity_from_race(df: pd.DataFrame) -> pd.DataFrame:
    """Add ethnicity values from race column.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with enriched ethnicity column
    """
    logger.info("Enriching ethnicity from race column")

    if RACE_COLUMN not in df.columns or ETHNICITY_COLUMN not in df.columns:
        return df

    df[RACE_COLUMN] = df[RACE_COLUMN].fillna("")
    df[ETHNICITY_COLUMN] = df[ETHNICITY_COLUMN].fillna("")

    ethnicity_mappings = {
        "Haitian": "Haitian",
        "Chinese": "Chinese",
        "Korean": "Korean",
        "Japanese": "Japanese",
    }

    for race_val, ethnicity_val in ethnicity_mappings.items():
        mask = df[RACE_COLUMN] == race_val
        df.loc[mask, ETHNICITY_COLUMN] = ethnicity_val

    df.loc[df[ETHNICITY_COLUMN] == "nan", ETHNICITY_COLUMN] = None
    df.loc[df[ETHNICITY_COLUMN] == "n", ETHNICITY_COLUMN] = None
    df.loc[df[ETHNICITY_COLUMN] == "", ETHNICITY_COLUMN] = None

    return df


def clean_people_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize people-related columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned people columns
    """
    logger.info("Cleaning people columns (sex, race, ethnicity)")

    return apply_mapping_transform(
        df,
        columns=[RACE_COLUMN, ETHNICITY_COLUMN, SEX_COLUMN],
        mappings=[RACE_MAP, ETHNICITY_MAP, SEX_MAP],
        case="title"
    )


def clean_location_column(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the location column.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned location column
    """
    logger.info("Cleaning location column")

    if LOCATION_COLUMN in df.columns:
        df[LOCATION_COLUMN] = (
            df[LOCATION_COLUMN]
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

    if RESIDENCE_STATE_COLUMN in df.columns:
        df[RESIDENCE_STATE_COLUMN] = df[RESIDENCE_STATE_COLUMN].replace("", "CT")

    for col in GEO_COLUMNS:
        if col in df.columns:
            df[col] = (
                df[col]
                .fillna("")
                .astype(str)
                .str.split("(")
                .str[0]
                .str.strip()
            )

    for idx, col in enumerate(CITY_COLUMNS):
        geo_col = GEO_COLUMNS[idx]
        if col not in df.columns or geo_col not in df.columns:
            continue
        mask = df[col].isna() | df[col].eq("")
        extracted_values = df.loc[mask, geo_col].apply(
            get_city_from_geo_location
        )
        for i, (idx_val, val) in enumerate(extracted_values.items()):
            if pd.notna(val):
                df.at[idx_val, col] = val

    for idx, col in enumerate(STATE_COLUMNS):
        geo_col = GEO_COLUMNS[idx]
        if col not in df.columns or geo_col not in df.columns:
            continue
        mask = df[col].isna() | df[col].eq("")
        extracted_values = df.loc[mask, geo_col].apply(
            get_state_from_geo_location
        )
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

    df = apply_mapping_transform(
        df,
        columns=CITY_COLUMNS,
        mappings=[CITY_MAP] * len(CITY_COLUMNS),
        case="upper"
    )

    df = apply_mapping_transform(
        df,
        columns=COUNTY_COLUMNS,
        mappings=[COUNTY_MAP] * len(COUNTY_COLUMNS),
        case="upper"
    )

    df = apply_mapping_transform(
        df,
        columns=STATE_COLUMNS,
        mappings=[STATE_MAP] * len(STATE_COLUMNS),
        case="upper"
    )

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

    if CAUSE_OF_DEATH_COLUMN in df.columns:
        df[CAUSE_OF_DEATH_COLUMN] = (
            df[CAUSE_OF_DEATH_COLUMN]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.title()
        )

    if OTHER_SIGNIFICANT_CONDITIONS_COLUMN in df.columns:
        df = apply_mapping_transform(
            df,
            columns=[OTHER_SIGNIFICANT_CONDITIONS_COLUMN],
            mappings=[OTHER_CONDITIONS_MAP],
            case="title"
        )

    return df


def clean_drug_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize drug-related columns.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with cleaned drug columns
    """
    logger.info("Cleaning drug columns")

    for col in SUBSTANCE_COLUMNS:
        if col in df.columns:
            df[col] = df[col].replace([np.nan, "nan", ""], "N").replace(DRUGS_MAP)

    for col in DRUG_EXTRA_COLUMNS:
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

    y_n_map = {
        "Y": "Y", "y": "Y", "yes": "Y", "YES": "Y", "Yes": "Y",
        "N": "N", "n": "N", "no": "N", "NO": "N", "No": "N",
    }

    named_drug_source_cols = ['any_opioid', 'other']
    named_drug_cols = [col for col in named_drug_source_cols if col in df.columns]

    if not named_drug_cols:
        logger.info("No named drug columns found, skipping extraction")
        return df

    for col in named_drug_cols:
        df[col] = (
            df[col].fillna("").astype(str).str.strip().replace(y_n_map).str.lower()
        )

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

    unique_drugs = [
        NAMED_SUBSTANCES_MAP.get(d, d)
        for d in unique_drugs
        if d.lower() not in ["y", "n"]
    ]

    unique_drugs = list(set(unique_drugs))

    logger.info(f"Found {len(unique_drugs)} unique named drugs")

    if not unique_drugs:
        return df

    combined_text = df[named_drug_cols].fillna("").apply(lambda x: " ".join(x), axis=1)
    new_drug_data = {}

    for drug in unique_drugs:
        pattern = r"\b" + re.escape(drug) + r"\b"
        mask = combined_text.str.contains(pattern, na=False, regex=True)
        new_drug_data[drug] = np.where(mask, "Y", "N")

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

    existing_cols_to_drop = [col for col in COLUMNS_TO_DROP if col in df.columns]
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

    df[AGE_COLUMN] = pd.to_numeric(df[AGE_COLUMN], errors="coerce")

    pat = re.compile(r"^\s*$|^nan$|^null$", flags=re.IGNORECASE)
    df = df.replace(pat, None, regex=True)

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

    load_dotenv()

    input_path = args.input or os.environ.get("PATH_TO_DATASET")
    output_path = args.output or os.environ.get("CSV_LOCATION_EXPORT_PATH", "data/output")
    validation_path = args.validation_data or os.environ.get(
        "PATH_TO_US_LOCATION_VALIDATION_DATASET"
    )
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
        df = load_dataset(input_path)
        df = normalize_column_names(df)
        df = convert_column_types(df)

        df = enrich_ethnicity_from_race(df)
        df = clean_people_columns(df)

        df = clean_location_column(df)
        df = fill_missing_location_data(df)
        df = clean_location_columns(df)

        if not args.skip_validation:
            df = validate_location_data(df, validation_path, skip=False)

        df = clean_death_columns(df)

        df = clean_drug_columns(df)
        df = extract_named_drugs(df)

        df = drop_unnecessary_columns(df)
        df = finalize_null_values(df)

        output_file = export_cleaned_data(df, output_path)

        logger.info(f"Successfully processed {len(df)} rows")
        logger.info(f"Output saved to: {output_file}")

        return 0

    except Exception as e:
        logger.error(f"Error processing data: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
