import pandas as pd

from pipeline.extract import (
    extract_mineral_technology
)

from pipeline.transform import (
    transform_minerals, 
    transform_technologies
)


def calculate_mineral_scores(
    minerals: pd.DataFrame,
    mineral_technology: pd.DataFrame,
    ) -> pd.DataFrame:

    scores = (
        mineral_technology
        .groupby("mineral_id")
        .size()
        .reset_index(name="mineral_score")
    )

    return minerals.merge(
        scores,
        on="mineral_id",
        how="left"
    ).fillna(0)

def calculate_company_scores(
    companies: pd.DataFrame,
    company_minerals: pd.DataFrame,
    minerals_scores: pd.DataFrame
    ) -> pd.DataFrame:

    merge = companies.merge(
        company_minerals,
        on="company_id",
        how="left"
    ).merge(
        minerals_scores,
        on="mineral_id",
        how="left"
    ).fillna(0)

    company_scores = (
        merge
        .groupby("company_id")["mineral_score"]
        .sum()
        .reset_index(name="company_score")
    )

    return companies.merge(
        company_scores,
        on="company_id",
        how="left"
    ).fillna(0) 