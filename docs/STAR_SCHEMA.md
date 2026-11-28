# Star schema

**Fact grain:** one order per row after duplicate order IDs are removed during cleaning.

```mermaid
erDiagram
  DIM_DATE ||--o{ FACT_SALES : date_key
  DIM_PRODUCT ||--o{ FACT_SALES : product_key
  DIM_REGION ||--o{ FACT_SALES : region_key
  DIM_CUSTOMER ||--o{ FACT_SALES : customer_key
  DIM_DATE {
    NUMBER date_key PK
    DATE full_date
    NUMBER year_num
    NUMBER quarter_num
    NUMBER month_num
    VARCHAR month_name
  }
  DIM_PRODUCT {
    NUMBER product_key PK
    VARCHAR product_id
    VARCHAR product_name
    VARCHAR category
  }
  DIM_REGION {
    NUMBER region_key PK
    VARCHAR region_name
  }
  DIM_CUSTOMER {
    NUMBER customer_key PK
    VARCHAR customer_id
    VARCHAR customer_name
    NUMBER age
    VARCHAR gender
    VARCHAR city
  }
  FACT_SALES {
    NUMBER sales_key PK
    VARCHAR order_id
    NUMBER date_key FK
    NUMBER product_key FK
    NUMBER region_key FK
    NUMBER customer_key FK
    NUMBER quantity
    NUMBER unit_price
    NUMBER discount_pct
    NUMBER sales_amount
    NUMBER profit_amount
    NUMBER shipping_cost
    CHAR return_flag
    VARCHAR order_status
    VARCHAR payment_method
    NUMBER days_to_ship
  }
```

Each dimension has a one-to-many relationship to FACT_SALES. The cleaned CSV is one row per order, so `order_id` is unique in the fact table.
