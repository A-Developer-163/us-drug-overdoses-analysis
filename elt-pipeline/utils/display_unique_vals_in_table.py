from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
import pandas as pd

console = Console()

def display_unique_in_table(df, columns=None, title="Unique Values", 
                         column_style="cyan", value_style="blue", 
                         title_style="red", show_header=True):
    # If no columns specified, use all columns
    if columns is None:
        columns = df.columns.tolist()
    
    # Create table
    table = Table(title=title, show_header=show_header, header_style=title_style)
    table.add_column("Column", style=column_style, width=12)
    table.add_column("Unique Values", style=value_style)
    
        # Add rows for each column
    for col in columns:
        if col in df.columns:
            subset = df[col]
            
            # Check if we got a DataFrame (e.g., due to MultiIndex or list input)
            if isinstance(subset, pd.DataFrame):
                unique_vals = subset.stack().unique()
            else:
                # Original logic for Series
                unique_vals = subset.sort_values().unique()

            # Convert all values to string and join with comma
            unique_str = ", ".join(str(val) for val in unique_vals)
            table.add_row(str(col), unique_str)
        else:
            table.add_row(str(col), "[red]Column not found[/red]")
    
    console.print(table)

