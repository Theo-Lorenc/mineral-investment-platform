from sqlalchemy import URL, create_engine

from pipeline.settings import (
    PGDATABASE,
    PGHOST,
    PGPASSWORD,
    PGPORT,
    PGUSER,
)

engine = create_engine(
    URL.create(
        "postgresql+psycopg2",
        username=PGUSER,
        password=PGPASSWORD,
        host=PGHOST,
        port=int(PGPORT),
        database=PGDATABASE,
    )
)