from pathlib import Path
import json
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "sales.db"
CHARTS = ROOT / "reports" / "charts"
KPI_FILE = ROOT / "reports" / "kpis.json"

def main():
    if not DB.exists():
        raise FileNotFoundError("Database missing. Run: python src/03_load_sql.py")
    CHARTS.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB) as con:
        df = pd.read_sql_query("""
            SELECT f.*, r.region_name AS region, c.category_name AS category
            FROM fact_sales f
            JOIN dim_region r USING(region_id)
            JOIN dim_category c USING(category_id)
        """, con, parse_dates=["order_date"])
    kpis = {"total_orders": int(df["order_id"].nunique()), "total_revenue": round(float(df["revenue"].sum()), 2), "total_profit": round(float(df["profit"].sum()), 2), "average_order_value": round(float(df.groupby("order_id")["revenue"].sum().mean()), 2)}
    KPI_FILE.parent.mkdir(parents=True, exist_ok=True)
    KPI_FILE.write_text(json.dumps(kpis, indent=2), encoding="utf-8")
    monthly = df.assign(month=df["order_date"].dt.to_period("M").astype(str)).groupby("month")["revenue"].sum()
    by_region = df.groupby("region")["revenue"].sum().sort_values()
    by_category = df.groupby("category")["revenue"].sum().sort_values()
    monthly.plot(kind="line", marker="o", title="Monthly Revenue")
    plt.ylabel("Revenue"); plt.xlabel("Month"); plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(CHARTS / "monthly_revenue.png"); plt.close()
    by_region.plot(kind="bar", title="Revenue by Region")
    plt.ylabel("Revenue"); plt.tight_layout(); plt.savefig(CHARTS / "revenue_by_region.png"); plt.close()
    by_category.plot(kind="bar", title="Revenue by Category")
    plt.ylabel("Revenue"); plt.tight_layout(); plt.savefig(CHARTS / "revenue_by_category.png"); plt.close()
    (df.groupby("category")["profit"].sum().sort_values()).plot(kind="bar", title="Profit by Category")
    plt.ylabel("Profit"); plt.tight_layout(); plt.savefig(CHARTS / "profit_by_category.png"); plt.close()
    print("KPIs and four charts exported.")

if __name__ == "__main__":
    main()
