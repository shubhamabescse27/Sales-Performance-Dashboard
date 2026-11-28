# Demo video script (2–3 minutes)

1. **Introduction (15 sec):** State the business problem and explain that the dataset is a synthetic Kaggle practice dataset.
2. **Python cleaning (35 sec):** Show the raw source file, run `python src/02_clean_data.py`, and open `reports/data_quality_report.json`. Explain duplicate order handling, invalid dates, quantity sentinel 999, and preserved negative profit.
3. **Oracle SQL (35 sec):** Show the star schema, staging/load script, KPI view, monthly aggregation and Top 10 window-function query. Only claim successful execution if run against an Oracle instance.
4. **Power BI (60 sec):** Show five KPI cards, monthly sales trend, regional sales, Top 10 products, category visual, three slicers and drill-down.
5. **Reconciliation (20 sec):** Show the filled reconciliation table and the <=0.1% total-sales variance. Do not show TODO values as completed.
6. **Conclusion (10 sec):** Summarize the main finding and GitHub repository.

Record the final walkthrough only after the actual PBIX is saved and Oracle/Power BI reconciliation is measured.
