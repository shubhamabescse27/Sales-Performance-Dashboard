# Sales Performance Dashboard – Project Report

## 1. Abstract
This project implements a retail sales analytics workflow using the Kaggle Retail Sales Dataset: pandas-based data cleaning, an Oracle SQL star schema, analytical SQL queries and a Power BI dashboard specification.

## 2. Problem Statement
Retail transaction exports contain missing values, duplicate order IDs, mixed date formats and invalid quantity values. The project prepares a consistent order-level dataset and makes monthly, product and regional sales performance measurable.

## 3. Objectives
- Clean and validate source retail transactions with Python/pandas.
- Model Date, Product, Region and Customer dimensions around a Fact Sales table in Oracle.
- Calculate sales, profit, orders, units, margin and return metrics.
- Identify the Top 10 products and monthly sales trend.
- Build a Power BI report with at least five KPIs, three slicers and drill-down.
- Reconcile CSV, Oracle and Power BI sales totals within 0.1%.

## 4. Tools and Technologies
Python, pandas, Oracle SQL, SQL*Loader, Power BI Desktop, DAX, Matplotlib, pytest and GitHub Actions.

## 5. Data Source and Cleaning
The source is the Kaggle Retail Sales Dataset (4,310 rows and 21 columns), described by its public mirror as synthetic practice data. It is not real HCL/company data. The source CSV is downloaded separately because redistribution terms are not confirmed.

Cleaning rules:
- Remove fully empty rows, missing order IDs and duplicate order IDs (keep first).
- Parse mixed date formats and exclude invalid dates rather than fabricating replacements.
- Remove non-positive quantities and the quantity sentinel 999.
- Require positive sales_amount and positive unit_price where present.
- Preserve negative profit as a valid loss.
- Retain source sales_amount and profit without recalculating.
- Keep customer_satisfaction nulls; they are outside the selected sales KPIs.

The Python pipeline writes a data-quality JSON report, cleaned CSV, insight summary and charts. See DATA_SOURCE_AND_DICTIONARY.md.

## 6. Database Design
Oracle star schema:
- DIM_DATE: calendar attributes.
- DIM_PRODUCT: product and category.
- DIM_REGION: region.
- DIM_CUSTOMER: customer descriptors.
- FACT_SALES: one cleaned order per row, measures and dimension foreign keys.

DDL, staging table, SQL*Loader control file, load statements and analysis queries are under `oracle/`.

## 7. Key Performance Indicators
Total Sales, Total Profit, Total Orders, Units Sold, Profit Margin %, Average Order Value and Return Rate %. Definitions are in KPI_DEFINITIONS.md.

## 8. Power BI Report Specification
The required report contains five KPI cards, monthly sales line chart, regional sales chart, Top 10 products chart, category visual, at least three slicers and drill-down hierarchies. DAX measures and dimension-table definitions are in `powerbi/`.

## 9. Verification

Python retained 4,066 of 4,310 records after applying the cleaning rules. Its total sales were 231,163,547.02, profit was 42,763,505.14, and units sold were 22,373. The independently summed original sales amounts for the accepted orders equal the cleaned CSV total.

Oracle 23ai Free loaded all 4,066 accepted rows via SQL*Loader. Oracle sales differed from the accepted source by 0.00%. The monthly trend and Top 10 products matched to the cent. The browser dashboard's KPI totals and chart values were checked with full and filtered data.

The Power BI project is included. Power BI Desktop refresh, validation and the final PBIX export are pending. Overall CSV/Oracle/Power BI acceptance remains pending. See `reports/reconciliation.json` for the comparison.

## 10. Conclusion

South led regional sales. Electronics / Laptop was the highest-selling product and August 2024 had the highest monthly sales across the included orders. The accompanying demo shows how filtering changes these views.
