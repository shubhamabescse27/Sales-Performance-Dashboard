# Power BI handoff checklist

The repository currently contains the Power BI measures and report build specification. The actual PBIX binary must be authored and saved in Power BI Desktop; this repository update does not fabricate a PBIX.

- [ ] Import the cleaned source CSV (not synthetic sample when the required Kaggle file is available).
- [ ] Build the star schema and relationships.
- [ ] Add the DAX measures from powerbi/DAX_Measures.dax.
- [ ] Add five KPI cards.
- [ ] Add monthly sales trend.
- [ ] Add regional sales chart.
- [ ] Add Top 10 products chart.
- [ ] Add category chart.
- [ ] Add Year/Month, Region and Category slicers.
- [ ] Verify region slicer filters every visual.
- [ ] Reconcile row count and sales total against CSV and Oracle (<=0.1% variance).
- [ ] Save as powerbi/Sales_Performance_Dashboard.pbix.
- [ ] Commit PBIX and screenshots to GitHub.

Do not mark the project submission-ready until this checklist and docs/DATA_RECONCILIATION_TEMPLATE.md are completed with evidence.
