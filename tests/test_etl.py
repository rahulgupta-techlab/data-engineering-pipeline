import pandas as pd
import pytest

from etl.transform import transform


@pytest.fixture
def raw_df():
    return pd.DataFrame(
        [
            {"order_id": "1", "customer_id": "C1", "order_date": "2026-07-01", "amount": "10.5", "currency": "eur", "status": "Delivered"},
            {"order_id": "2", "customer_id": "C2", "order_date": "2026-07-01", "amount": None, "currency": "EUR", "status": "shipped"},
            {"order_id": "3", "customer_id": "C3", "order_date": "not-a-date", "amount": "5.0", "currency": "EUR", "status": "pending"},
            {"order_id": "4", "customer_id": "C4", "order_date": "2026-07-02", "amount": "-5.0", "currency": "EUR", "status": "pending"},
            {"order_id": "5", "customer_id": "C5", "order_date": "2026-07-02", "amount": "20.0", "currency": "usd", "status": "weird"},
        ]
    )


def test_transform_drops_rows_with_missing_amount(raw_df):
    result = transform(raw_df)
    assert "2" not in result["order_id"].values


def test_transform_drops_rows_with_invalid_date(raw_df):
    result = transform(raw_df)
    assert "3" not in result["order_id"].values


def test_transform_drops_negative_amounts(raw_df):
    result = transform(raw_df)
    assert "4" not in result["order_id"].values


def test_transform_normalizes_status_and_currency(raw_df):
    result = transform(raw_df)
    row1 = result[result["order_id"] == "1"].iloc[0]
    assert row1["status"] == "delivered"
    assert row1["currency"] == "EUR"

    row5 = result[result["order_id"] == "5"].iloc[0]
    assert row5["status"] == "unknown"
    assert row5["currency"] == "USD"


def test_transform_adds_order_month(raw_df):
    result = transform(raw_df)
    row1 = result[result["order_id"] == "1"].iloc[0]
    assert row1["order_month"] == "2026-07"
