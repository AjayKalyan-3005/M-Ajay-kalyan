import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(3005)
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

regions = ["North", "South", "East", "West"]
segments = ["Consumer", "Corporate", "Small Business"]
channels = ["Online", "Retail", "Distributor"]
categories = {
    "Technology": [
        ("Laptop", 1150),
        ("Monitor", 320),
        ("Printer", 260),
        ("Tablet", 480),
    ],
    "Office Supplies": [
        ("Office Chair", 180),
        ("Desk", 420),
        ("Notebook", 24),
        ("Storage Unit", 210),
    ],
    "Furniture": [
        ("Conference Table", 760),
        ("Bookshelf", 280),
        ("Filing Cabinet", 340),
        ("Standing Desk", 520),
    ],
}

region_factor = {"North": 1.08, "South": 0.94, "East": 1.02, "West": 1.12}
segment_factor = {"Consumer": 0.96, "Corporate": 1.08, "Small Business": 1.02}
channel_factor = {"Online": 1.04, "Retail": 1.00, "Distributor": 0.92}

with (DATA_DIR / "sales_data.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow([
        "order_id", "order_date", "region", "category", "product",
        "segment", "channel", "quantity", "sales", "profit",
    ])

    start = date(2023, 1, 1)
    order_number = 10001
    for index in range(2400):
        order_date = start + timedelta(days=random.randint(0, 1094))
        region = random.choice(regions)
        segment = random.choice(segments)
        channel = random.choice(channels)
        category = random.choice(list(categories))
        product, base_price = random.choice(categories[category])
        quantity = random.randint(1, 8)

        year_growth = 1 + (order_date.year - 2023) * 0.08
        discount = random.choice([0.0, 0.05, 0.10, 0.15])
        seasonal = 1.15 if order_date.month in (11, 12) else 1.0
        sales = round(
            base_price
            * quantity
            * region_factor[region]
            * segment_factor[segment]
            * channel_factor[channel]
            * year_growth
            * seasonal
            * (1 - discount),
            2,
        )

        margin_target = {"Technology": 0.19, "Office Supplies": 0.24, "Furniture": 0.16}[category]
        margin_noise = random.uniform(-0.07, 0.06)
        profit = round(sales * max(0.05, margin_target + margin_noise - discount), 2)

        writer.writerow([
            f"ORD-{order_number}", order_date.isoformat(), region, category, product,
            segment, channel, quantity, sales, profit,
        ])
        order_number += 1

print(f"Created {DATA_DIR / 'sales_data.csv'} with 2,400 rows")
