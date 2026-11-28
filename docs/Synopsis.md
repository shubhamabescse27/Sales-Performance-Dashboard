# Project Synopsis
## Sales Performance Dashboard

### 1. Introduction
This project analyzes retail sales transactions using Python/pandas, Oracle SQL and Power BI. It follows the requirements of Project No. 1 in the supplied project selection workbook.

### 2. Problem Statement
Raw retail transactions can contain duplicate order IDs, missing values, mixed date formats and invalid quantity values. Business users need reliable monthly, product and regional performance reporting.

### 3. Objectives
- Clean the Kaggle retail dataset using pandas.
- Create an Oracle star schema with Date, Product, Region and Customer dimensions and a Fact Sales table.
- Calculate sales, profit, orders, units, margin and return KPIs.
- Identify the Top 10 products and monthly sales trend.
- Build a Power BI report with at least five KPI cards, three slicers and drill-down.
- Reconcile CSV, Oracle and Power BI sales totals with <=0.1% variance.

### 4. Tools and Technologies
| Technology | Purpose |
|---|---|
| Python and pandas | Data cleaning, validation and analysis |
| Oracle SQL | Star schema, joins, GROUP BY, views and window functions |
| SQL*Loader | Loading cleaned CSV into Oracle staging |
| Power BI Desktop and DAX | Interactive KPI dashboard |
| Matplotlib | Supporting analytical charts |
| pytest and GitHub Actions | Automated checks |

### 5. Methodology
1. Download the Kaggle Retail Sales Dataset and place it in `data/raw/retail_sales_dataset.csv`.
2. Run the pandas cleaning pipeline and inspect the data-quality report.
3. Create Oracle dimensions and Fact Sales using the provided DDL, SQL*Loader control file and load script.
4. Run KPI, monthly trend, regional and Top 10 product queries.
5. Import the cleaned CSV or Oracle model into Power BI; create the specified visuals, slicers and drill-down.
6. Reconcile row counts, total sales, monthly trend and Top 10 products across the three systems.
7. Record a short demo after the final PBIX and reconciliation are complete.

### 6. Expected Outputs
- Cleaned CSV and data-quality report.
- Oracle DDL, staging/load scripts and analysis queries.
- Power BI DAX measures, dimension table definitions and final PBIX.
- Star schema diagram, KPI definitions, insights summary, README and demo video.

### 7. Scope and Limitations
The selected Kaggle source is a synthetic practice dataset, not actual HCL data. Oracle execution and the final PBIX/reconciliation evidence are still required before final submission.

### 8. Conclusion
The project demonstrates a complete retail analytics workflow from data cleaning to dimensional SQL analysis and interactive business intelligence reporting.
