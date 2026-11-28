-- Load data/clean/sales_clean.csv into STG_SALES with sales_staging.ctl first.
CREATE TABLE stg_sales (
 order_id VARCHAR2(50), order_date_txt VARCHAR2(30), customer_id VARCHAR2(50),
 customer_name VARCHAR2(200), age NUMBER(5), gender VARCHAR2(30), region VARCHAR2(100),
 city VARCHAR2(100), product_category VARCHAR2(100), product_name VARCHAR2(200),
 quantity NUMBER(12,2), unit_price NUMBER(14,2), discount_pct NUMBER(8,5),
 sales_amount NUMBER(16,2), profit NUMBER(16,2), shipping_cost NUMBER(14,2),
 payment_method VARCHAR2(50), customer_satisfaction NUMBER(5,2), return_flag CHAR(1),
 order_status VARCHAR2(30), days_to_ship NUMBER(5), product_id VARCHAR2(300),
 date_key NUMBER(8), year NUMBER(4), month_num NUMBER(2), month_name VARCHAR2(15),
 profit_margin NUMBER(12,6)
);
INSERT INTO dim_date(date_key,full_date,year_num,quarter_num,month_num,month_name)
SELECT DISTINCT s.date_key,TO_DATE(s.order_date_txt,'YYYY-MM-DD'),s.year,
 TO_NUMBER(TO_CHAR(TO_DATE(s.order_date_txt,'YYYY-MM-DD'),'Q')),s.month_num,s.month_name
FROM stg_sales s WHERE NOT EXISTS(SELECT 1 FROM dim_date d WHERE d.date_key=s.date_key);
MERGE INTO dim_product p USING (SELECT product_id,MAX(product_name) product_name,MAX(product_category) product_category FROM stg_sales GROUP BY product_id) s
ON(p.product_id=s.product_id)
WHEN NOT MATCHED THEN INSERT(product_id,product_name,category) VALUES(s.product_id,s.product_name,s.product_category);
MERGE INTO dim_region r USING(SELECT DISTINCT region FROM stg_sales) s ON(r.region_name=s.region)
WHEN NOT MATCHED THEN INSERT(region_name) VALUES(s.region);
MERGE INTO dim_customer c USING(SELECT customer_id,MAX(customer_name) customer_name,MAX(age) age,MAX(gender) gender,MAX(city) city FROM stg_sales GROUP BY customer_id) s
ON(c.customer_id=s.customer_id)
WHEN NOT MATCHED THEN INSERT(customer_id,customer_name,age,gender,city)
VALUES(s.customer_id,s.customer_name,s.age,s.gender,s.city);
INSERT INTO fact_sales(order_id,date_key,product_key,region_key,customer_key,quantity,unit_price,
 discount_pct,sales_amount,profit_amount,shipping_cost,return_flag,order_status,payment_method,days_to_ship)
SELECT s.order_id,s.date_key,p.product_key,r.region_key,c.customer_key,s.quantity,s.unit_price,
 s.discount_pct,s.sales_amount,s.profit,s.shipping_cost,s.return_flag,s.order_status,s.payment_method,s.days_to_ship
FROM stg_sales s JOIN dim_product p ON p.product_id=s.product_id
JOIN dim_region r ON r.region_name=s.region
JOIN dim_customer c ON c.customer_id=s.customer_id
WHERE NOT EXISTS(SELECT 1 FROM fact_sales f WHERE f.order_id=s.order_id);
COMMIT;
