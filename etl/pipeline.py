"""Orchestrates extract -> transform -> load for the orders pipeline."""
from __future__ import annotations

import logging
from pathlib import Path

from etl.extract import extract
from etl.load import load
from etl.transform import transform

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SOURCE_CSV = DATA_DIR / "sample_input.csv"
WAREHOUSE_DB = DATA_DIR / "warehouse.db"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)


def run(source_csv: Path = SOURCE_CSV, warehouse_db: Path = WAREHOUSE_DB) -> int:
    logger.info("Extracting from %s", source_csv)
    raw = extract(source_csv)

    logger.info("Transforming %d raw rows", len(raw))
    clean = transform(raw)

    logger.info("Loading %d rows into %s", len(clean), warehouse_db)
    rows_written = load(clean, warehouse_db)

    logger.info("Pipeline complete: %d rows written", rows_written)
    return rows_written


if __name__ == "__main__":
    run()
