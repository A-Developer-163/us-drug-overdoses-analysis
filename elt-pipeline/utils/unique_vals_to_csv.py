# --------------------------------------------------------------
# imports – put these at the top of the module that defines the function
# --------------------------------------------------------------
import re
from pathlib import Path
from typing import Any, Literal, Sequence, Union
import pandas as pd

from utils.create_csv import create_csv_file_from_df


def unique_vals_to_csv(
    col_names: Sequence[str],
    df: pd.DataFrame,
    new_col_name: str,
    case: Literal["lower", "upper", "title", "original"] = "original",
    dir_path: Union[str, Path] = ".",
    csv_name: str = "output",
) -> None:
    """
    Extract the unique values from one or more DataFrame columns,
    clean them
    """

    """"
    Parameters
    ----------
    col_names : 
        Column names in df whose values will be collected.
    df : 
        Source DataFrame.
    new_col_name : 
        new name of the column that will hold the cleaned 
        values in the resulting CSV.
       case:
        - upper: turns all strings to upppercase
        - lower: turns all strings to lowercase (default)
        - title: turns all strings to title

    dir_path : Union[str, pathlib.Path], default "."
        Destination folder.  It will be created if it does not exist.
    csv_name : 
        The name of created csv
    Returns
    -------
    None:
        function writes a file to disk.
    """
    
    def _clean(value: Any) -> str:
        """
        Helper function to standardise string, and apply case
        """
        s = str(value).strip()             
        s = re.sub(r"\s+", " ", s)          

        # case conversion 
        if case == "lower":
            s = s.lower()
        elif case == "upper":
            s = s.upper()
        elif case == "title":
            s = s.title()
        # if case is neither one of the above, do nothing
        return s

    #  validation
    if not isinstance(df, pd.DataFrame):
        raise TypeError("`df` must be a pandas.DataFrame, is type {0}".format(type(df)))

    missing = set(col_names) - set(df.columns)
    if missing:
        raise ValueError(
            "The following column(s) are not present in the DataFrame:".format({sorted(missing)})
        )

    # ----------------------------------------------------------
    # clean the column values
    collected: list[str] = []
    for col in col_names:
        cleaned = (
            df[col]
            .dropna()
            .apply(_clean)
            .loc[lambda s: s != ""]  # - discard empty strings that could appear after cleaning.
            .tolist()
        )
        collected.extend(cleaned)

    # Deduplicate → deterministic ordering (case‑insensitive primary sort)
    unique_vals = sorted(set(collected), key=lambda x: (x.lower(), x))

    # ----------------------------------------------------------
    # creating the output dataframe

    # adding an id column
    out_df = pd.DataFrame({
    #"id": range(1, len(unique_vals) + 1),
    new_col_name: unique_vals,
})
   
    out_df.index = pd.RangeIndex(start=1, stop=len(out_df) + 1, step=1)
    out_df.index.name = "id"
    # ----------------------------------------------------------
    create_csv_file_from_df(dir_path=dir_path,csv_name=csv_name, df=out_df)