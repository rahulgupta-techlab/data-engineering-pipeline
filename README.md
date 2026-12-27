# Data Engineering Pipeline

An ETL pipeline: it extracts raw CSV data, cleans and transforms it, and loads it into a warehouse table, with logging and data-quality checks at every stage.

> **The source code is private.** This page shows what the project does and how well it works.
> Code walkthroughs and a demo are available on request:
> [email me](mailto:rahulg1397rg@gmail.com?subject=Code%20access%3A%20data-engineering-pipeline) or send a message on [LinkedIn](https://www.linkedin.com/in/rahul-gupta-49508b144/).

## What it does

- **Extract, transform, load** as separate stages that map directly onto tasks in Airflow or Databricks.
- **Data-quality checks:** rows with missing required fields are removed and logged with the reason, instead of failing silently.
- **Portable:** SQLite by default; Postgres, Databricks or Snowflake by changing the connection string.
- **Reproducible:** runs in Docker.

## Results

A compact, tested reference for the ETL pattern.

## Tech stack

Python · pandas · SQLAlchemy · SQLite · Docker

## Status

Complete demo project with automated tests.

## Access to the code

The full source code is in a private repository. Access is given on request, read-only:
[email me](mailto:rahulg1397rg@gmail.com?subject=Code%20access%3A%20data-engineering-pipeline) or send a message on [LinkedIn](https://www.linkedin.com/in/rahul-gupta-49508b144/).

## License

Copyright (c) 2026 Rahul Gupta. All rights reserved. See [LICENSE](LICENSE).
