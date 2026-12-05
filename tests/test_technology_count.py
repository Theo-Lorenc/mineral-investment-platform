import pandas as pd

from pipeline.transform import technology_count

def test_copper_used_in_three_technologies():

    df = pd.DataFrame(
        {
            "mineral_name": [
                "Copper",
                "Copper",
                "Copper",
                "Lithium",
            ]
        }
    )

    result = technology_count(df)

    copper_count = result.loc[
        result["mineral_name"] == "Copper", 
        "technology_count"    
    ].iloc[0]

    assert copper_count == 3