import pandas as pd

def clean_minerals(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate minerals."""
    
    return df.drop_duplicates()

def technology_count(df):
    return (
        df.groupby("mineral_name")
        .size()
        .reset_index(name="technology_count")
    )

def company_exposure(df):

    return (
        df.groupby("company_name")
        .size()
        .reset_index(name="mineral_exposure")
    )