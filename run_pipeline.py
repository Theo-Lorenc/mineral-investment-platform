from pipeline.extract import extract_minerals
from pipeline.transform import clean_minerals

def main():

    minerals = extract_minerals()

    mineral = clean_minerals(minerals)

    print(mineral)