import pandas as pd

from pipeline.transform import clean_minerals

def test_duplicates_removed():

    df = pd.DataFrame(
        {
            "mineral_name": [
                "Copper",
                "Copper",
                "Lithium",
            ]
        }
    )

    result = clean_minerals(df)

    assert len(result) == 2