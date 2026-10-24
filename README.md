# Data Engineering Pipeline

A small, runnable ETL pipeline: extract raw CSV data, clean and transform it with
pandas, and load it into a SQLite warehouse table, orchestrated by a single
pipeline runner with per-stage logging and basic data-quality checks.

Built as a compact, readable reference for the extract/transform/load pattern
that scales conceptually to Databricks/Spark or Airflow-orchestrated pipelines -
the stages here (`extract`, `transform`, `load`) map directly onto tasks in a
DAG-based orchestrator.

## Stack

- Python 3.11, pandas, SQLAlchemy
- SQLite as the target warehouse (swap the connection string for Postgres/
  Databricks/Snowflake without changing pipeline logic)
- Docker for a reproducible run environment

## Project layout

```
etl/
  extract.py    # reads the raw CSV
  transform.py  # cleans, type-casts, and derives columns
  load.py       # writes to the SQLite warehouse table
  pipeline.py   # orchestrates extract -> transform -> load, with logging
data/
  sample_input.csv
tests/
  test_etl.py
```

## Running it

```bash
pip install -r requirements.txt
python -m etl.pipeline
```

This produces `data/warehouse.db` with a cleaned `orders` table.

### With Docker

```bash
docker build -t data-engineering-pipeline .
docker run --rm -v "$(pwd)/data:/app/data" data-engineering-pipeline
```

## Data quality checks

`transform.py` drops rows with missing required fields and logs how many rows
were dropped and why, rather than failing silently or crashing the whole run -
the kind of guardrail that matters once a pipeline is scheduled and unattended.

## Tests

```bash
pytest tests/
```

## License

Copyright (c) 2026 Rahul Gupta. All rights reserved. Published for viewing and evaluation only; copying or reuse requires written permission. See [LICENSE](LICENSE).
