from pipeline.transform import (
    transform_minerals, 
    transform_companies,
    transform_technologies
    )
from pipeline.extract import (
    extract_minerals,
    extract_companies,
    extract_technologies,
    extract_mineral_technology,
    extract_company_minerals
)

from pipeline.scoring import (
    calculate_mineral_scores,
    calculate_company_scores
)


def main():

    # Extract data
    minerals = extract_minerals()
    companies = extract_companies()
    technologies = extract_technologies()
    mineral_technology = extract_mineral_technology()
    company_minerals = extract_company_minerals()
    # Transform data
    minerals = transform_minerals(minerals)
    companies = transform_companies(companies)
    technologies = transform_technologies(technologies)   

    # Calculate scores
    minerals_scores = calculate_mineral_scores(minerals, mineral_technology)
    companies_scores = calculate_company_scores(companies, company_minerals, minerals_scores)

    print("Mineral Scores:")
    print(minerals_scores)
    print("Company Scores:")
    print(companies_scores)

if __name__ == "__main__":
    main()