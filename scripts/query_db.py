from __future__ import annotations

import os
import sqlite3
from pathlib import Path

import pandas as pd
from tabulate import tabulate

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "ecommerce.db"
OUTPUT_CSV = DATA_DIR / "joined_output.csv"

QUERY = """
SELECT
    c.customer_id,
    c.name AS customer_name,
    p.product_id,
    p.product_name,
    o.order_id,
    o.order_date,
    oi.quantity,
    p.price,
    (oi.quantity * p.price) AS total_amount
FROM customers AS c
JOIN orders AS o ON c.customer_id = o.customer_id
JOIN order_items AS oi ON o.order_id = oi.order_id
JOIN products AS p ON oi.product_id = p.product_id
ORDER BY o.order_date DESC
LIMIT 20
"""


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found at {DB_PATH}. Run ingest_sqlite.py first.")

    os.makedirs(DATA_DIR, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(QUERY, conn)

    print(tabulate(df, headers="keys", tablefmt="psql", showindex=False))
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Saved joined output to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
