# Problem statement and KPI definitions

## Problem statement
Build a reproducible retail sales analytics workflow that cleans transaction-level CSV data, stores a dimensional model in Oracle SQL, and presents sales performance in Power BI.

## KPI definitions
| KPI | Definition |
|---|---|
| Total Sales | Sum of valid line-level sales_amount after discounts |
| Total Profit | Sum of profit_amount |
| Total Orders | Distinct count of order_id |
| Units Sold | Sum of quantity |
| Profit Margin | Total Profit / Total Sales |
| Average Order Value | Total Sales / Total Orders |
| Monthly Sales | Sum of sales_amount grouped by calendar month |
| Regional Sales | Sum of sales_amount grouped by region |

## Data-quality rules
- Remove exact duplicate transaction rows.
- Parse order dates consistently.
- Reject/report null order IDs, null product IDs and invalid dates.
- Reject/report negative quantity or sales; do not silently convert them.
- Recompute sales only when source fields and business formula are confirmed.

## Source note
The brief specifies a Kaggle retail sales CSV. Existing generated sample data is synthetic demo data and must not be represented as Kaggle data. Reconciliation must remain pending until the actual source CSV is loaded.
