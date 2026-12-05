import pandas as pd

def extract_minerals() -> pd.DataFrame:
    """Load mineral data from csv."""
    
    return pd.read_csv("data/minerals.csv")