# Project Synopsis
## Sales Performance Dashboard

### 1. Introduction
The Sales Performance Dashboard is an end-to-end data analytics project that demonstrates how raw sales records can be transformed into clean, queryable information and presented through an interactive dashboard. The implementation uses Python, Pandas, SQLite, SQL, Matplotlib, and Streamlit.

### 2. Problem Statement
Sales data is difficult to interpret when it is stored as unstructured or inconsistent records. Decision-makers need a clear way to review revenue, profit, order volume, product-category performance, regional performance, and monthly trends.

### 3. Objectives
- Generate a reproducible sample sales dataset.
- Clean records and validate dates, dimensions, quantities, prices, and discounts.
- Store the cleaned records in a relational SQLite database.
- Organize sales facts and descriptive dimensions using a simple star-schema design.
- Calculate key performance indicators (KPIs) and answer business questions with SQL.
- Present trends and comparisons in a filterable Streamlit dashboard.
- Test data-quality rules and automate checks through GitHub Actions.

### 4. Tools and Technologies
| Technology | Purpose |
|---|---|
| Python | Pipeline implementation |
| Pandas | Data cleaning and transformation |
| SQLite and SQL | Relational storage and business queries |
| Matplotlib | Exported analytical charts |
| Streamlit | Interactive dashboard |
| Pytest | Automated data-quality tests |
| Git and GitHub Actions | Version control and continuous integration |

### 5. Methodology
1. Generate 1,200 synthetic raw sales records using a reproducible random seed.
2. Remove duplicate and invalid records and recalculate derived revenue and profit values.
3. Load the cleaned dataset into SQLite, separating transaction facts from region and category dimensions.
4. Execute analytical queries and calculate revenue, profit, order count, average order value, and category/region/month summaries.
5. Export four charts and KPI data for reporting.
6. Display interactive filters, KPI cards, charts, and filtered transaction records in Streamlit.
7. Run automated tests and a dashboard HTTP smoke test in GitHub Actions.

### 6. Expected Outputs
- Raw and cleaned CSV datasets.
- SQLite database containing sales facts and dimensions.
- SQL schema and business queries.
- KPI summary and four analytical charts.
- Streamlit dashboard with region, category, and date filters.
- Automated test results and project documentation.

### 7. Scope and Limitations
The current dataset is synthetic and intended for academic demonstration. It does not represent HCL, any real organization, or actual customer transactions. Results should therefore be interpreted as illustrative, not as real business performance. Dashboard behavior is tested automatically through an HTTP smoke test; visual usability should also be reviewed manually in a browser.

### 8. Conclusion
The project demonstrates a complete analytics workflow from data generation and validation through relational storage, KPI analysis, visualization, and dashboard delivery. It provides a foundation that could later be adapted to real sales data by replacing the synthetic data generator and updating access, privacy, and data-quality controls.

### 9. How to Run
Install dependencies using `pip install -r requirements.txt`, then run the four scripts in order:
```bash
python src/01_generate_data.py
python src/02_clean_data.py
python src/03_load_sql.py
python src/04_analysis_charts.py
python -m pytest -q
streamlit run app/streamlit_app.py
```
