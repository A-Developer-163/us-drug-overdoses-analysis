import re
from pathlib import Path
import pandas as pd

def create_csv_file_from_df(dir_path: str, csv_name: str, df: pd.DataFrame) -> str:
    """
    Create a CSV file from a DataFrame with proper error handling.

    Args:
        dir_path: Directory path where the CSV will be saved
        csv_name: Name of the CSV file (must end with .csv)
        df: DataFrame to export

    Returns:
        str: Full path to the created CSV file

    Raises:
        ValueError: If csv_name is invalid or df is empty/None
        IOError: If path exists but is not a directory
        OSError: If directory creation or file write fails
    """
    if df is None or df.empty:
        raise ValueError("Cannot create CSV: DataFrame is None or empty")

    if not str(csv_name).lower().endswith(".csv"):
        raise ValueError(f"The csv file name '{csv_name}' is invalid (doesn't end with .csv)")

    try:
        dest_dir = Path(dir_path).expanduser().resolve()
        if dest_dir.exists() and not dest_dir.is_dir():
            raise IOError(f"The specified path {dir_path} exists but is a file, not a directory.")
        dest_dir.mkdir(parents=True, exist_ok=True)
        csv_path = dest_dir / csv_name

        df.to_csv(csv_path, index=False)
        return str(csv_path)

    except PermissionError:
        raise OSError(f"Permission denied: Cannot write to {csv_path}")
    except OSError as e:
        raise OSError(f"Failed to create CSV file at {csv_path}: {e}")
    except Exception as e:
        raise OSError(f"Unexpected error creating CSV file: {e}")