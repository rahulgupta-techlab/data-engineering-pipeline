"""Load stage: write the cleaned DataFrame to the warehouse table."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine


def load(df: pd.DataFrame, db_path: Path, table_name: str = "orders") -> int:
    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    return len(df)
