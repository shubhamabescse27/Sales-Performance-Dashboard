# Power BI handoff

1. Double-click `run_project.bat` to populate the local Power BI model from the accepted orders.
2. Open `powerbi/Sales.pbip` in Power BI Desktop and refresh. Confirm 4,066 rows and 231,163,547.02 sales.
3. Confirm five KPI cards. Try Region, Category and Year separately and together. Select the trend and drill from month to day.
4. Save as `Sales_Performance_Dashboard.pbix`.
5. With slicers cleared, run `powerbi/Reconciliation.dax` in DAX Query View. Save the result with its headers as `reports/powerbi_validation.csv`.
6. Run `python src/07_reconcile.py` and check the status in `reports/reconciliation.json`.
