# Power BI report build guide

The project brief requires a genuine Power BI PBIX. This guide and DAX file are report specifications, not a PBIX file.

## Model
1. Import the cleaned CSV using Power BI Desktop.
2. Create dimension tables for Date, Product, Region and Customer; keep matching keys in Fact Sales.
3. Create one-to-many, single-direction relationships from each dimension to Fact Sales.
4. Mark Dim Date as the date table using full_date.
5. Add measures from DAX_Measures.dax.

## Required report visuals
- Five KPI cards: Total Sales, Total Profit, Total Orders, Units Sold, Profit Margin.
- Monthly trend line chart: month/year and Total Sales.
- Regional performance bar chart: Region and Total Sales.
- Top 10 products bar chart: Product Name and Total Sales, visual filter Top N = 10.
- Category performance chart.
- At least three slicers: Year/Month, Region and Category; optional Segment.
- Drill-down: Year > Quarter > Month and Category > Product.

## Validation
Compare CSV sales total with Oracle SUM(sales_amount) and Power BI Total Sales. Variance percentage = ABS(system total - CSV total) / CSV total * 100; required <= 0.1%. Check row counts, Top 10 products and monthly totals.

Save the completed report from Power BI Desktop as powerbi/Sales_Performance_Dashboard.pbix and commit it. Do not rename another file type to PBIX.
