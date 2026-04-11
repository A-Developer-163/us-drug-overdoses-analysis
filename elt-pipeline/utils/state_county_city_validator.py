from __future__ import annotations
import pandas as pd
from rich.console import Console
from rich.table import Table
from typing import Literal
from typing import Dict, Literal, Tuple

class StateCountyCityValidator:
    """
    Class to produce a df which shows if the df State/County/City combination is valid.
    Returns a df with the initial columns names and values,
    and two more columns: is_valid: bool and error_cause: str (what's invalid)
    """ 
    
    def __init__(self, 
                 df: pd.DataFrame,
                 col_names: Dict[str, str],
                 val_col_names: Dict[str, str],
                 file_path: str,
                 case: Literal["upper", "lower", "title"] = "lower") -> None:
    
        #--------------------------------------------------------------
        # the dataset to be validated
        # ----------------------------------------------------------
        self.col_names, self.val_col_names = col_names, val_col_names
        # Use dictionary values to select columns
        self.df = df[list(col_names.values())].copy()  # operate on a copy, not the original
        self.df["is_valid"] = False  # add bool checking column
        self.df["err_msg"] = ""  # add error message column
        self.case = case.lower()
        self.console = Console()
        #-------------------------------------------------
        # The validation dataset
        #-------------------------------------------------
        self.val_df = pd.read_csv(file_path, dtype=str)  # dataframe to validate against
        self.val_df = self.val_df[list(val_col_names.values())].copy()
        self.val_df = self._norm_df(self.val_df, list(val_col_names.values()))
        
        # Use dictionary keys to create validation sets
        self.val_state_set = set(self.val_df[val_col_names["state"]])
        self.val_county_set = set(self.val_df[val_col_names["county"]])
        self.val_city_set = set(self.val_df[val_col_names["city"]])

    def _normalise_series(self, s: pd.Series) -> pd.Series:
     
        s = s.astype(str).str.strip()
        if isinstance(self.case, str):
            c = self.case.lower()
            if c == "lower":
                s = s.str.lower()
            elif c == "upper":
                s = s.str.upper()
            elif c == "title":
                s = s.str.title()
            else:
                raise ValueError("case string must be 'lower', 'upper', or 'title'")
        return s

    def _norm_df(self, df: pd.DataFrame, col_names: list) -> pd.DataFrame:
       
        for col in col_names:
            df[col] = self._normalise_series(df[col])
        return df

    def _validate_row(self,
                     state: str,
                     county: str,
                     city: str) -> Tuple[bool, str]:
      
        # validation block
        if state not in self.val_state_set:
            return False, f"{state} not found in state validation set."
        else:
            if county not in self.val_county_set:
                return False, f"The county: {county} not found in state: {state}."
            else:
                if city not in self.val_city_set:
                    return False, f"The city: {city} not found in county: {county} for the state: {state}."
                else:
                    return True, ""

    def validate(self) -> pd.DataFrame:
        # normalizing the columns
        self.df = self._norm_df(self.df, list(self.col_names.values()))
        
        # Use dictionary values to access columns by their names
        state_col = self.col_names["state"]
        county_col = self.col_names["county"]
        city_col = self.col_names["city"]
        
        self.df[["is_valid", "err_msg"]] = self.df.apply(
            lambda r: pd.Series(self._validate_row(
                r[state_col],
                r[county_col],
                r[city_col]
            )),
            axis=1
        )
        return self.df

    def display_validated_results(self, display_type: Literal["all", "valid", "invalid"] = "all") -> None:
        """Displays results in a Rich table."""
        self.console.print("Validation Results:", style="bold blue")

        # Create a Rich Table object
        table = Table(show_header=True, header_style="bold magenta")
        
        # Add columns from the DataFrame
        for col in self.df.columns:
            table.add_column(str(col))

        # Filter the DataFrame based on display_type
        if display_type.lower() == "all":
            df_to_show = self.df
        elif display_type.lower() == "valid":
            df_to_show = self.df[self.df['is_valid'] == True]
        elif display_type.lower() == "invalid":
            df_to_show = self.df[self.df['is_valid'] == False]
        else:
            raise ValueError("display_type must be 'all', 'valid', or 'invalid'")
        
        # Add rows to the Rich table
        for index, row in df_to_show.iterrows():
            # Convert all values to string for display
            table.add_row(*[str(val) for val in row])

        self.console.print(table)

    def display_validation_counts(self, display_type: Literal["all", "valid", "invalid"] = "all") -> None:
        """
        Display the count of entries using Rich's styled print.
        """
        self.console.print("Validation Counts:", style="bold blue")
        
        total_count = len(self.df)
        valid_count = len(self.df[self.df['is_valid']])
        invalid_count = len(self.df[~self.df['is_valid']])
        
        # Use Rich's markup for styling
        if display_type.lower() == "all":
            self.console.print(f"Total records: [bold green]{total_count}[/bold green]")
        elif display_type.lower() == "valid":
            self.console.print(f"Valid records: [bold green]{valid_count}[/bold green]")
        elif display_type.lower() == "invalid":
            self.console.print(f"Invalid records: [bold red]{invalid_count}[/bold red]")
        else:
            raise ValueError("display_type must be 'all', 'valid', or 'invalid'")