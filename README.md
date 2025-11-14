# Synthetic E-commerce Data

## Overview
Synthetic E-commerce Data is a lightweight toolkit for generating mock retail data, loading it into SQLite, and running example analytics queries. It is ideal for prototyping dashboards, testing ETL pipelines, or teaching SQL joins without exposing real customer information.

## Requirements
- Python 3.9+
- pip

## Installation
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # optional, see below
```
This project has no pinned dependencies file. Install on demand:
```bash
pip install faker pandas tabulate
```

## Usage
1. Generate CSV snapshots:
```bash
python scripts/generate_data.py
```
2. Load CSVs into SQLite:
```bash
python scripts/ingest_sqlite.py
```
3. Query joined data and export results:
```bash
python scripts/query_db.py
```

## Expected Outputs
- `data/*.csv` files with synthetic customers, products, orders, order_items, and reviews.
- `ecommerce.db` SQLite database with five tables, each refreshed on every ingestion run.
- `query_db.py` prints a 20-row preview of joined order data and saves the same rows to `data/joined_output.csv`.

## Folder Structure
```
synthetic-ecom-data/
├─ data/
├─ scripts/
│  ├─ generate_data.py
│  ├─ ingest_sqlite.py
│  └─ query_db.py
├─ ecommerce.db
├─ .gitignore
└─ README.md
```
