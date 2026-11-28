# Star schema

Fact grain: one order line per product within an order.

Dimensions:
- DIM_DATE: date_key, full_date, year_num, quarter_num, month_num, month_name
- DIM_PRODUCT: product_key, product_id, product_name, category, sub_category
- DIM_REGION: region_key, region_name, country
- DIM_CUSTOMER: customer_key, customer_id, customer_name, segment

Fact:
- FACT_SALES: sales_key, order_id, order_line, date_key, product_key, region_key, customer_key, quantity, unit_price, discount_pct, sales_amount, profit_amount

Each dimension has a one-to-many relationship to FACT_SALES.
