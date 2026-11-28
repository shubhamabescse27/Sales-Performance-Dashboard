"""Compatibility entry point: validates the committed Kaggle source file.
No synthetic transactions are generated in this project."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "retail_sales_dataset.csv"

def main():
    if not RAW.exists():
        raise FileNotFoundError(f"Missing Kaggle source CSV: {RAW}")
    df = pd.read_csv(RAW)
    print(f"Source loaded: {len(df):,} rows × {len(df.columns)} columns")
    print("Columns:", ", ".join(df.columns))

if __name__ == "__main__":
    main()
