from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "sales.db"

st.set_page_config(page_title="Sales Performance Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Performance Dashboard")
st.caption("Synthetic sales dataset | Python • Pandas • SQLite • Streamlit")

if not DB.exists():
    st.warning("Database not found. Run the pipeline commands from README.md first.")
    st.stop()

@st.cache_data
def load_data():
    with sqlite3.connect(DB) as con:
        return pd.read_sql_query("""
            SELECT f.order_id, f.order_date, f.product, f.quantity, f.unit_price,
                   f.discount, f.revenue, f.cost, f.profit,
                   r.region_name AS region, c.category_name AS category
            FROM fact_sales f
            JOIN dim_region r USING(region_id)
            JOIN dim_category c USING(category_id)
        """, con, parse_dates=["order_date"])

df = load_data()
regions = ["All"] + sorted(df.region.unique().tolist())
categories = ["All"] + sorted(df.category.unique().tolist())
c1, c2, c3 = st.columns(3)
region = c1.selectbox("Region", regions)
category = c2.selectbox("Category", categories)
date_range = c3.date_input("Order date range", value=(df.order_date.min().date(), df.order_date.max().date()))

filtered = df.copy()
if region != "All": filtered = filtered[filtered.region == region]
if category != "All": filtered = filtered[filtered.category == category]
if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = date_range
    filtered = filtered[filtered.order_date.dt.date.between(start, end)]

if filtered.empty:
    st.info("No records match these filters.")
    st.stop()

revenue = filtered.revenue.sum()
profit = filtered.profit.sum()
orders = filtered.order_id.nunique()
aov = filtered.groupby("order_id").revenue.sum().mean()
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Revenue", f"₹{revenue:,.2f}")
m2.metric("Total Profit", f"₹{profit:,.2f}")
m3.metric("Total Orders", f"{orders:,}")
m4.metric("Average Order Value", f"₹{aov:,.2f}")

left, right = st.columns(2)
with left:
    st.subheader("Monthly Revenue")
    monthly = filtered.assign(month=filtered.order_date.dt.to_period("M").astype(str)).groupby("month").revenue.sum()
    st.line_chart(monthly)
with right:
    st.subheader("Revenue by Region")
    st.bar_chart(filtered.groupby("region").revenue.sum())
left, right = st.columns(2)
with left:
    st.subheader("Revenue by Category")
    st.bar_chart(filtered.groupby("category").revenue.sum())
with right:
    st.subheader("Profit by Category")
    st.bar_chart(filtered.groupby("category").profit.sum())

st.subheader("Filtered sales records")
st.dataframe(filtered.sort_values("order_date", ascending=False), use_container_width=True)
st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False), "filtered_sales.csv", "text/csv")
