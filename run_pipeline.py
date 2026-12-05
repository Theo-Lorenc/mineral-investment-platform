from pipeline.extract import (
    extract_minerals,
    extract_mineral_technology,
)

from pipeline.transform import (
    clean_minerals,
    technology_count,
)

def main():

    minerals = extract_minerals()

    minerals = clean_minerals(minerals)

    print("\nMinerals Loaded")
    print(minerals)

    print(f"\nTotal Minerals: {len(minerals)}")

    relationships = extract_mineral_technology()

    print("\nMineral Technology Relationships")
    print(relationships)

    relationships = extract_mineral_technology()

    exposure = technology_count(relationships)

    print("\nTechnology Exposure")
    print(exposure)

if __name__ == "__main__":
    main()