import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.cleaning import clean_sales


def make_row(order_id="A", **overrides):
    row = {
        "order_id": order_id,
        "order_date": "2024-01-01",
        "region": "North",
        "category": "Tech",
        "product": "PC",
        "quantity": 2,
        "unit_price": 10,
        "discount": 0.1,
        "revenue": 999,  # Cleaning should recalculate this value.
        "cost": 8,
        "profit": 991,   # Cleaning should recalculate this value.
    }
    row.update(overrides)
    return row


def test_clean_sales_removes_duplicate_and_invalid_rows():
    sample = pd.DataFrame([
        make_row("A"),
        make_row("A"),
        make_row("B", quantity=-1),
    ])

    result = clean_sales(sample)

    assert len(result) == 1
    assert result.iloc[0]["order_id"] == "A"


def test_clean_sales_recalculates_revenue_and_profit():
    result = clean_sales(pd.DataFrame([make_row()]))

    assert result.iloc[0]["revenue"] == 18.0
    assert result.iloc[0]["profit"] == 10.0


def test_clean_sales_rejects_invalid_dates_and_missing_dimensions():
    sample = pd.DataFrame([
        make_row("A", order_date="not-a-date"),
        make_row("B", region=None),
        make_row("C", category=None),
        make_row("D", product=None),
        make_row("E"),
    ])

    result = clean_sales(sample)

    assert result["order_id"].tolist() == ["E"]


def test_clean_sales_rejects_invalid_quantity_price_and_discount():
    sample = pd.DataFrame([
        make_row("A", quantity=0),
        make_row("B", unit_price=-1),
        make_row("C", discount=-0.01),
        make_row("D", discount=1.01),
        make_row("E", quantity=3, unit_price=20, discount=0.25),
    ])

    result = clean_sales(sample)

    assert result["order_id"].tolist() == ["E"]
    assert result.iloc[0]["revenue"] == 45.0


def test_clean_sales_drops_missing_numeric_values():
    sample = pd.DataFrame([
        make_row("A", quantity=None),
        make_row("B", cost=None),
        make_row("C"),
    ])

    result = clean_sales(sample)

    assert result["order_id"].tolist() == ["C"]
