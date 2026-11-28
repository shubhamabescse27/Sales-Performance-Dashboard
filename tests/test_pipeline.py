import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.cleaning import clean_sales

def test_clean_sales_removes_duplicate_and_invalid_rows():
    sample = pd.DataFrame([
        {"order_id":"A", "order_date":"2024-01-01", "region":"North", "category":"Tech", "product":"PC", "quantity":2, "unit_price":10, "discount":0.1, "revenue":18, "cost":8, "profit":10},
        {"order_id":"A", "order_date":"2024-01-01", "region":"North", "category":"Tech", "product":"PC", "quantity":2, "unit_price":10, "discount":0.1, "revenue":18, "cost":8, "profit":10},
        {"order_id":"B", "order_date":"2024-01-01", "region":"South", "category":"Tech", "product":"PC", "quantity":-1, "unit_price":10, "discount":0.1, "revenue":-9, "cost":8, "profit":-17},
    ])
    result = clean_sales(sample)
    assert len(result) == 1
    assert result.iloc[0]["order_id"] == "A"
    assert result.iloc[0]["revenue"] == 18
