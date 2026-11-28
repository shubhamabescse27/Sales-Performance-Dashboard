from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "sales_raw.csv"
CLEAN = ROOT / "data" / "clean" / "sales_clean.csv"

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

def main():
    if not RAW.exists():
        raise FileNotFoundError("Raw data not found. Run: python src/01_generate_data.py")
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    result = clean_sales(pd.read_csv(RAW))
    result.to_csv(CLEAN, index=False)
    print(f"Cleaned rows: {len(result)}; saved to {CLEAN}")

if __name__ == "__main__":
    main()
