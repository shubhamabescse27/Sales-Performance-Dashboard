-- Oracle staging table and repeatable dimension/fact load.
-- Input contract: data/clean/sales_clean.csv with ISO dates (YYYY-MM-DD).
-- Run after oracle/01_schema.sql and after loading the CSV with sales_staging.ctl.

CREATE TABLE stg_sales (
  order_id VARCHAR2(50), order_date_txt VARCHAR2(40), region VARCHAR2(100),
  category VARCHAR2(100), product VARCHAR2(200), quantity NUMBER(12,2),
  unit_price NUMBER(12,2), discount NUMBER(8,5), revenue NUMBER(14,2),
  cost NUMBER(14,2), profit NUMBER(14,2)
);

-- Insert each distinct date once. The previous version referenced STG_SALES
-- from inside a non-correlated inline view; this version uses a valid alias.
INSERT INTO dim_date (date_key, full_date, year_num, quarter_num, month_num, month_name)
SELECT TO_NUMBER(TO_CHAR(s.order_date, 'YYYYMMDD')), s.order_date,
       EXTRACT(YEAR FROM s.order_date), TO_NUMBER(TO_CHAR(s.order_date, 'Q')),
       EXTRACT(MONTH FROM s.order_date), TRIM(TO_CHAR(s.order_date, 'Month'))
FROM (
  SELECT DISTINCT TO_DATE(order_date_txt, 'YYYY-MM-DD') AS order_date
  FROM stg_sales
  WHERE order_date_txt IS NOT NULL
) s
WHERE NOT EXISTS (
  SELECT 1 FROM dim_date d
  WHERE d.date_key = TO_NUMBER(TO_CHAR(s.order_date, 'YYYYMMDD'))
);

MERGE INTO dim_product p
USING (
  SELECT product AS product_id, MAX(product) AS product_name, MAX(category) AS category
  FROM stg_sales WHERE product IS NOT NULL GROUP BY product
) s
ON (p.product_id = s.product_id)
WHEN NOT MATCHED THEN
  INSERT (product_id, product_name, category) VALUES (s.product_id, s.product_name, s.category);

MERGE INTO dim_region r
USING (SELECT DISTINCT region AS region_name FROM stg_sales WHERE region IS NOT NULL) s
ON (r.region_name = s.region_name)
WHEN NOT MATCHED THEN INSERT (region_name) VALUES (s.region_name);

-- This source contract has no customer identifier, so use one explicit
-- Unknown member rather than inventing customer-level detail.
MERGE INTO dim_customer c
USING (SELECT 'UNKNOWN' AS customer_id, 'Unknown' AS customer_name, 'Unknown' AS segment FROM dual) s
ON (c.customer_id = s.customer_id)
WHEN NOT MATCHED THEN
  INSERT (customer_id, customer_name, segment) VALUES (s.customer_id, s.customer_name, s.segment);

-- Assumption: one row per order_id. If source has multiple order lines,
-- add a source line key and use it instead of the constant 1 below.
INSERT INTO fact_sales (
  order_id, order_line, date_key, product_key, region_key, customer_key,
  quantity, unit_price, discount_pct, sales_amount, profit_amount
)
SELECT s.order_id, 1,
       TO_NUMBER(TO_CHAR(TO_DATE(s.order_date_txt, 'YYYY-MM-DD'), 'YYYYMMDD')),
       p.product_key, r.region_key, c.customer_key,
       s.quantity, s.unit_price, s.discount, s.revenue, s.profit
FROM stg_sales s
JOIN dim_product p ON p.product_id = s.product
JOIN dim_region r ON r.region_name = s.region
JOIN dim_customer c ON c.customer_id = 'UNKNOWN'
WHERE NOT EXISTS (
  SELECT 1 FROM fact_sales f
  WHERE f.order_id = s.order_id AND f.order_line = 1
);

COMMIT;
