from pipeline.extract import extract_minerals

def test_extract_returns_dataframe():

    df = extract_minerals()

    assert len(df) > 0
    assert "mineral_name" in df.columns