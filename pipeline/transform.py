import pandas as pd

def clean_minerals(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate minerals."""
    
    return df.drop_duplicates()