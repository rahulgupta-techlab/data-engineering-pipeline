"""Transform stage: clean, type-cast, and derive columns for the warehouse table."""
from __future__ import annotations

import logging

import pandas as pd

logger = logging.getLogger(__name__)

REQUIRED_FIELDS = ["order_id", "customer_id", "order_date", "amount"]
VALID_STATUSES = {"pending", "shipped", "delivered", "cancelled"}


def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    before = len(df)

    df = df.dropna(subset=REQUIRED_FIELDS)
    dropped_missing = before - len(df)
    if dropped_missing:
        logger.warning("Dropped %d rows with missing required fields", dropped_missing)

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    invalid_dates = df["order_date"].isna().sum()
    if invalid_dates:
        logger.warning("Dropped %d rows with unparseable order_date", invalid_dates)
    df = df.dropna(subset=["order_date"])

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    invalid_amounts = df["amount"].isna().sum()
    if invalid_amounts:
        logger.warning("Dropped %d rows with non-numeric amount", invalid_amounts)
    df = df.dropna(subset=["amount"])
    df = df[df["amount"] >= 0]

    df["status"] = df["status"].str.lower().where(df["status"].str.lower().isin(VALID_STATUSES), "unknown")
    df["currency"] = df["currency"].fillna("EUR").str.upper()
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    logger.info("Transform complete: %d rows in, %d rows out", before, len(df))
    return df.reset_index(drop=True)
