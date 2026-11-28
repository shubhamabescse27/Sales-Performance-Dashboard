import pandas as pd

def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    numeric = ["quantity", "unit_price", "discount", "revenue", "cost", "profit"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.drop_duplicates(subset=["order_id"])
    df = df.dropna(subset=["order_id", "order_date", "region", "category", "product"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]
    df = df[(df["discount"] >= 0) & (df["discount"] <= 1)]
    df = df.dropna(subset=numeric)
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
    df["profit"] = (df["revenue"] - df["cost"]).round(2)
    return df.reset_index(drop=True)
