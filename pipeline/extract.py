import pandas as pd

def extract_minerals() -> pd.DataFrame:
    df_minerals = pd.read_csv("data/minerals.csv")
    return df_minerals

def extract_mineral_technology():
    df_mineral_technology = pd.read_csv("data/mineral_technology.csv")
    return df_mineral_technology

def extract_company_minerals():
    df_company_minerals = pd.read_csv("data/company_minerals.csv")
    return df_company_minerals

def extract_technologies():
    df_technologies = pd.read_csv("data/technologies.csv")
    return df_technologies

def extract_companies():
    df_companies = pd.read_csv("data/companies.csv")
    return df_companies