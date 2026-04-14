# --------------------------------------------------------------
# data_cleaner.py
# --------------------------------------------------------------
from __future__ import annotations

from typing import Mapping, Sequence, Union, Callable, Optional, Any, Literal
import pandas as pd


class ColumnCleaner:
    """
    Helper class that normalises strings - getting rid of whitespace, and standardising it based on case.

     Usage
        -------------
        >>> cleaner_name = ColumnCleaner(col_names=list_of_col_to_be_cleaned, col_mapping_vals=list_of_mapping_values)
        >>> cleaner_name.clean(df) #cleans the string values in the dataframe according to the mapping,strip and case values.
    """

    """
    Parameters
    ----------
    col_names:
        A list of the column names to be cleaned.
       

    col_mapping_vals:
       the values 

    strip:
        When True (default) leading/trailing whitespace is removed
        via ``Series.str.strip()``.

    case:
        - upper: turns all strings to upppercase
        - lower: turns all strings to lowercase (default)
        - title: turns all strings to title
    """

    def __init__(
        self,
        col_names: Sequence[str],
        col_mapping_vals: Optional[Mapping[str, Mapping[Any, Any]]] | None = None,
        *,
        strip: bool = True,
        case: Literal["upper", "lower", "title"] = "lower",
    ) -> None:
        self.col_names = list(col_names)                    
        self.col_mapping_vals: dict[str, dict[Any, Any]] = (
            {k.lower(): dict(v) for k, v in (col_mapping_vals or {}).items()}
        )
        self.strip = strip
        self.case = case

   
    def _clean_series(self, ser: pd.Series, mapping: Mapping[Any, Any] | None) -> pd.Series:
        s = ser.copy()

        if self.strip:
            s = s.astype(str).str.strip()

        elif isinstance(self.case, str):
            c = self.case.lower()
            if c == "lower":
                s = s.str.lower()
            elif c == "upper":
                s = s.str.upper()
            elif c == "title":
                s = s.str.title()
            else:
                raise ValueError("case string must be 'lower' or 'upper'")
        elif callable(self.case):
            s = self.case(s)

        if mapping:
                s = s.map(mapping).fillna(s)

        return s

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        if not isinstance(df, pd.DataFrame):
            raise TypeError("pandas DataFrame expected")
        
        if len(self.col_mapping_vals) != len(self.col_names):
            raise ValueError("The length of column names and mapping values should be equal")
        
        out = df.copy()              
        for col in self.col_names:
            mapping = self.col_mapping_vals.get(col)
            out[col] = self._clean_series(out[col].str.lower(), mapping)
        return out