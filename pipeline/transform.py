import pandas as pd

def transform_minerals(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    return df

def transform_companies(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    return df

def transform_technologies(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    return df
