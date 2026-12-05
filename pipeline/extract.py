import pandas as pd

def extract_minerals() -> pd.DataFrame:
    """Load mineral data from csv."""
    
    return pd.read_csv("data/minerals.csv")

def extract_mineral_technology():
    return pd.read_csv("data/mineral_technology.csv")