import pandas as pd

from pipeline.scoring import calculate_investment_score


def test_company_score():

    company_df = pd.DataFrame(
        {
            "company_name": ["BHP", "BHP"],
            "mineral_name": ["Copper", "Nickel"],
        }
    )

    exposure_df = pd.DataFrame(
        {
            "mineral_name": ["Copper", "Nickel"],
            "technology_count": [3, 1],
        }
    )

    result = calculate_investment_score(
        company_df,
        exposure_df,
    )

    score = result["investment_score"].iloc[0]

    assert score == 4