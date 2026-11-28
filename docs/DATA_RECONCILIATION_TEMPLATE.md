# Data reconciliation report

| Check | Clean CSV | Oracle | Power BI | Pass condition |
|---|---:|---:|---:|---|
| Row count | TODO | TODO | TODO | Exact match |
| Total sales | TODO | TODO | TODO | Difference <= 0.1% |
| Distinct orders | TODO | TODO | TODO | Exact match |
| Total units | TODO | TODO | TODO | Exact match |

Variance % = ABS(system total - CSV total) / CSV total * 100.

## Test cases
- Null/duplicate rows: duplicates removed and null-key rows rejected/reported.
- Negative amounts: invalid quantity/sales rejected/reported.
- Date errors: invalid dates quarantined.
- Region slicer: selection filters all KPI cards and charts.
- Top 10 products: compare Power BI visual with Oracle ranking.
- Monthly trend: compare each month with Oracle monthly aggregation.
- Sales reconciliation: require <= 0.1% variance.

Execution status: Not yet measured. Fill actual results and attach evidence before submission.
