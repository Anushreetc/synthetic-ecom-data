from __future__ import annotations

import csv
import os
import random
from pathlib import Path

from faker import Faker

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CUSTOMER_COUNT = 50
PRODUCT_COUNT = 20
ORDER_COUNT = 100
ORDER_ITEM_COUNT = 150
REVIEW_COUNT = 100
CATEGORIES = ["Electronics", "Clothing", "Books", "Home", "Toys"]


def ensure_data_dir() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)


def write_csv(file_path: Path, headers: list[str], rows: list[tuple]) -> None:
    with file_path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        writer.writerows(rows)


def generate_customers(fake: Faker) -> list[tuple]:
    return [
        (
            idx,
            fake.name(),
            fake.unique.email(),
            fake.city(),
        )
        for idx in range(1, CUSTOMER_COUNT + 1)
    ]


def generate_products(fake: Faker) -> list[tuple]:
    products = []
    for idx in range(1, PRODUCT_COUNT + 1):
        products.append(
            (
                idx,
                f"{fake.word().title()} {random.choice(['Pro', 'Plus', 'Max', 'Mini', 'Go'])}",
                random.choice(CATEGORIES),
                round(random.uniform(10, 500), 2),
            )
        )
    return products


def generate_orders(fake: Faker) -> list[tuple]:
    return [
        (
            idx,
            random.randint(1, CUSTOMER_COUNT),
            fake.date_between(start_date="-1y", end_date="today").isoformat(),
        )
        for idx in range(1, ORDER_COUNT + 1)
    ]


def generate_order_items() -> list[tuple]:
    return [
        (
            idx,
            random.randint(1, ORDER_COUNT),
            random.randint(1, PRODUCT_COUNT),
            random.randint(1, 5),
        )
        for idx in range(1, ORDER_ITEM_COUNT + 1)
    ]


def generate_reviews(fake: Faker) -> list[tuple]:
    return [
        (
            idx,
            random.randint(1, PRODUCT_COUNT),
            random.randint(1, 5),
            fake.sentence(nb_words=12),
        )
        for idx in range(1, REVIEW_COUNT + 1)
    ]


def main() -> None:
    fake = Faker()
    ensure_data_dir()

    dataset_plan = {
        "customers.csv": (["customer_id", "name", "email", "city"], generate_customers(fake)),
        "products.csv": (["product_id", "product_name", "category", "price"], generate_products(fake)),
        "orders.csv": (["order_id", "customer_id", "order_date"], generate_orders(fake)),
        "order_items.csv": (["order_item_id", "order_id", "product_id", "quantity"], generate_order_items()),
        "reviews.csv": (["review_id", "product_id", "rating", "review"], generate_reviews(fake)),
    }

    for filename, (headers, rows) in dataset_plan.items():
        write_csv(DATA_DIR / filename, headers, rows)
        print(f"Wrote {len(rows)} rows to {filename}")


if __name__ == "__main__":
    main()
