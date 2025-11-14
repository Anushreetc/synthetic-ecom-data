from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "ecommerce.db"
TABLE_FILES = {
    "customers": DATA_DIR / "customers.csv",
    "products": DATA_DIR / "products.csv",
    "orders": DATA_DIR / "orders.csv",
    "order_items": DATA_DIR / "order_items.csv",
    "reviews": DATA_DIR / "reviews.csv",
}


def main() -> None:
    missing = [name for name, path in TABLE_FILES.items() if not path.exists()]
    if missing:
        raise FileNotFoundError(f"Missing CSV files: {', '.join(missing)}")

    with sqlite3.connect(DB_PATH) as conn:
        for table, csv_path in TABLE_FILES.items():
            df = pd.read_csv(csv_path)
            df.to_sql(table, conn, if_exists="replace", index=False)
            print(f"Loaded {len(df)} rows into table '{table}'")

    print(f"Database ready at {DB_PATH}")


if __name__ == "__main__":
    main()
