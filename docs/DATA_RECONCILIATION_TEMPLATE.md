# Sales and row reconciliation

| Metric | Accepted source / cleaned CSV | Oracle Database 23ai Free | Power BI Desktop |
|---|---:|---:|---|
| Accepted rows | 4,066 | 4,066 | Pending |
| Total sales | 231,163,547.02 | 231,163,547.02 | Pending |
| Sales difference from accepted source | 0.00% | 0.00% | Pending |
| Monthly and Top 10 product tables | CSV reference | Both match | Pending |

The raw file contains 4,310 records, including 244 records removed by the recorded cleaning rules. For the source comparison, the pipeline looks up each accepted order ID in the original CSV and verifies its sales value. The Oracle exports come from the loaded fact table and its related dimensions.

Each tool must match the accepted row count. The sales difference is absolute difference divided by accepted source sales, expressed as a percentage. The threshold is 0.1%. Monthly and Top 10 values must also match to the cent.

After running Power BI Desktop, run `powerbi/Reconciliation.dax` and export the result with headers to `reports/powerbi_validation.csv`. Execute `python src/07_reconcile.py` to refresh the overall result. Machine-readable inputs and outputs are in `reports/`.
