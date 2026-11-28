from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "sales_raw.csv"

def main():
    rng = np.random.default_rng(42)
    n = 1200
    dates = pd.to_datetime(rng.choice(pd.date_range("2024-01-01", "2025-12-31", freq="D"), n))
    categories = np.array(["Electronics", "Furniture", "Clothing", "Office Supplies"])
    regions = np.array(["North", "South", "East", "West"])
    products = {
        "Electronics": ["Laptop", "Headphones", "Monitor", "Keyboard"],
        "Furniture": ["Chair", "Desk", "Bookshelf", "Table"],
        "Clothing": ["Shirt", "Jeans", "Jacket", "Shoes"],
        "Office Supplies": ["Notebook", "Pen Set", "Printer Paper", "Stapler"],
    }
    category = rng.choice(categories, n)
    product = [rng.choice(products[c]) for c in category]
    qty = rng.integers(1, 8, n)
    price = rng.uniform(8, 900, n).round(2)
    discount = rng.choice([0, .05, .10, .15, .20], n, p=[.45, .15, .20, .12, .08])
    revenue = (qty * price * (1 - discount)).round(2)
    cost = (revenue * rng.uniform(.48, .82, n)).round(2)
    df = pd.DataFrame({
        "order_id": [f"ORD-{i:05d}" for i in range(1, n + 1)],
        "order_date": dates, "region": rng.choice(regions, n), "category": category,
        "product": product, "quantity": qty, "unit_price": price, "discount": discount,
        "revenue": revenue, "cost": cost,
    })
    df["profit"] = (df["revenue"] - df["cost"]).round(2)
    df.loc[5, "region"] = None
    df.loc[17, "quantity"] = -2
    df.loc[31, "order_id"] = df.loc[30, "order_id"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Generated {len(df)} rows: {OUT}")

if __name__ == "__main__":
    main()
