from pathlib import Path
import sys
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.cleaning import clean_sales

def sample():
    return pd.DataFrame([
        {"order_id":"A","order_date":"2024-01-01","region":"North","product_category":"Tech","product_name":"PC","quantity":2,"unit_price":10,"discount_pct":0.1,"sales_amount":18,"profit":5,"return_flag":False},
        {"order_id":"A","order_date":"2024-01-01","region":"North","product_category":"Tech","product_name":"PC","quantity":2,"unit_price":10,"discount_pct":0.1,"sales_amount":18,"profit":5,"return_flag":False},
        {"order_id":"B","order_date":"2024-02-01","region":"West","product_category":"Home","product_name":"Desk","quantity":999,"unit_price":20,"discount_pct":0.1,"sales_amount":100,"profit":-5,"return_flag":False},
        {"order_id":"C","order_date":"2024-03-01","region":"East","product_category":"Home","product_name":"Lamp","quantity":1,"unit_price":10,"discount_pct":0.0,"sales_amount":10,"profit":-2,"return_flag":True},
    ])

def test_deduplicates_order_and_removes_999_quantity_sentinel():
    clean, report = clean_sales(sample())
    assert clean.order_id.tolist() == ["C"]
    assert report["source_rows"] == 4
    assert report["clean_rows"] == 1

def test_negative_profit_is_preserved_and_return_flag_is_boolean():
    clean, _ = clean_sales(sample())
    assert clean.iloc[0].profit == -2
    assert bool(clean.iloc[0].return_flag) is True

def test_required_fields_are_enforced():
    raw = sample().drop(columns=["product_name"])
    try:
        clean_sales(raw)
    except ValueError as exc:
        assert "product_name" in str(exc)
    else:
        raise AssertionError("Expected missing required column error")
