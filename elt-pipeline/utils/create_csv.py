import re
from pathlib import Path
import pandas as pd

def create_csv_file_from_df(dir_path: str, csv_name: str, df: pd.DataFrame):
    if str(csv_name).lower().endswith(".csv") == False:
        raise ValueError(f"The csv file name {csv_name} is invaild (doesn't end with .csv)")
    
    dest_dir = Path(dir_path).expanduser().resolve()
    if dest_dir.exists() and not dest_dir.is_dir():
        raise IOError(f"The specified path {dir_path} exists but is a file, not a directory.")
    dest_dir.mkdir(parents=True, exist_ok=True)
    csv_path = dest_dir / csv_name
    df.to_csv(csv_path, index=False)