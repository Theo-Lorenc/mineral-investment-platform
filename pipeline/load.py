from pipeline.db import engine

def load_minerals(df):
    """Load minerals into PostgreSQL."""

    df.to_sql(
        "minerals",
        engine,
        if_exists="append",
        index=False
    )