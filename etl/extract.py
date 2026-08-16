"""Extract stage: read the raw source CSV into a DataFrame."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

RAW_COLUMNS = ["order_id", "customer_id", "order_date", "amount", "currency", "status"]


def extract(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, dtype=str)
    missing = set(RAW_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"Source CSV is missing expected columns: {sorted(missing)}")
    return df
