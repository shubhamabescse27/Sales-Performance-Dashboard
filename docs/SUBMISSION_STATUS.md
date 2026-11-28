# Submission status

| Deliverable | Status |
|---|---|
| Problem statement and KPI definitions | Included in the report and documentation |
| Star schema | Diagram in `docs/Star_Schema.png`, with table definitions under `oracle/` |
| Python cleaning and local reports | Run against the Kaggle mirror. Ten CSV checks and three pytest cases passed |
| Oracle DDL, staging, load, joins, GROUP BY, views and window queries | Executed on Oracle Database 23ai Free. SQL*Loader accepted all 4,066 cleaned records |
| Monthly trend and Top 10 products | Oracle outputs matched the Python CSV exports by value |
| Browser dashboard | Tested with full dataset, Region only, and Region + Category + Year. Five KPIs and four charts |
| Power BI project | Source project with five KPI cards, three slicers and monthly-to-day drill-down configuration |
| Power BI Desktop file and runtime verification | Pending refresh, interactive checks, PBIX save and DAX query execution on Windows |
| Data-quality report and insights | Generated and included under `reports/` |
| Narrated demo | Included under `demo/`. It demonstrates the browser dashboard |

Raw CSV has 4,310 rows. Python retained 4,066 orders. The same 4,066 orders in the original source sum to **231,163,547.02**, identical to the cleaned CSV and Oracle fact table. Their total sales variance is **0.00%**. The overall acceptance result remains pending until Power BI Desktop produces its own exports. See `reports/reconciliation.json`.

Run `run_project.bat` before opening `powerbi/Sales.pbip`. The downloadable project contains an empty model template. The script downloads the public source, cleans it and populates the model on your computer. When the Power BI results are exported, `python src/07_reconcile.py` checks them against the same accepted-source baseline.
