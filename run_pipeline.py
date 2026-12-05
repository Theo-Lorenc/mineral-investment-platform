from pipeline.extract import extract_minerals
from pipeline.transform import clean_minerals
from pipeline.load import load_minerals


def main():

    minerals = extract_minerals()

    mineral = clean_minerals(minerals)

    load_minerals(mineral)

    print("pipeline completed.")

if __name__ == "__main__":
    main()