# Sales Performance Dashboard – Project Report

## 1. Abstract
This project demonstrates an end-to-end sales analytics workflow. A reproducible synthetic dataset is generated, cleaned, loaded into a relational star schema, analysed with SQL and Python, and presented through an interactive Streamlit dashboard.

## 2. Problem Statement
Raw sales records are difficult to interpret without consistent cleaning, aggregation and visualization. The project organizes sales data and provides summary metrics and interactive views to support basic business analysis.

## 3. Objectives
- Generate and clean structured sales data.
- Design a SQLite star schema with one fact table and two dimension tables.
- Calculate revenue, profit, order count and average order value.
- Visualize monthly, regional and category-level performance.
- Provide filters and downloadable data in a Streamlit dashboard.

## 4. Tools and Technologies
Python, Pandas, NumPy, SQLite, SQL, Matplotlib, Streamlit, Git and GitHub.

## 5. Methodology
1. Generate 1,200 synthetic sales records with a fixed random seed.
2. Introduce a few controlled data-quality issues.
3. Remove duplicate IDs, missing required fields and invalid quantities/discounts.
4. Load data into `fact_sales`, `dim_region` and `dim_category`.
5. Run KPI and aggregation queries.
6. Export four charts and display interactive charts in Streamlit.
7. Execute automated tests.

## 6. Database Design
- `fact_sales`: order-level measures and foreign keys.
- `dim_region`: unique region identifiers and names.
- `dim_category`: unique category identifiers and names.

## 7. Key Performance Indicators
- Total Revenue = sum of sales revenue.
- Total Profit = sum of revenue minus cost.
- Total Orders = distinct order count.
- Average Order Value = total revenue divided by distinct orders.

## 8. Visualizations
The project exports monthly revenue, revenue by region, revenue by category and profit by category charts.

## 9. Limitations
The dataset is synthetic, not collected from a real organization. The generated values are suitable for demonstrating a workflow but should not be presented as real business findings.

## 10. Conclusion
The project combines data preparation, SQL modeling, analysis, visualization and reporting in a repeatable workflow. Future improvements could include real business data, additional dimensions, role-based access and deployment.
