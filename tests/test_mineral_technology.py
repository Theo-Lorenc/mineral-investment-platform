import pandas as pd

def test_mineral_cvan_have_multiple_technologies():

    df = pd.DataFrame(
        {
            "mineral_name": [
                "Copper",
                "Copper",
                "Copper"
            ],
            "technology_name": [
                "EV Batteries",
                "Data Centres",
                "Wind Turbines"
            ]
        }
    )

    assert len(df) == 3