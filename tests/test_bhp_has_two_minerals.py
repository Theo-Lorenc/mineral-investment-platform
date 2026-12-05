import pandas as pd

from pipeline.transform import company_exposure

def test_bhp_has_two_minerals():

    df = pd.DataFrame(
        {
            "company_name": [
                "BHP",
                "BHP",
                "Rio Tinto",
            ]
        }
    )

    result = company_exposure(df)

    exposure = result.loc[
        result["company_name"] == "BHP",
        "mineral_exposure"
    ].iloc[0]

    assert exposure == 2
