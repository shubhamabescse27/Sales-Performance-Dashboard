-- Staging table for the cleaned CSV. Load with SQL*Loader control file.
CREATE TABLE stg_sales (
 order_id VARCHAR2(50), order_date_txt VARCHAR2(40), region VARCHAR2(100),
 category VARCHAR2(100), product VARCHAR2(200), quantity NUMBER(12,2),
 unit_price NUMBER(12,2), discount NUMBER(8,5), revenue NUMBER(14,2), cost NUMBER(14,2), profit NUMBER(14,2)
);

-- After loading stg_sales, populate dimensions.
INSERT INTO dim_date(date_key,full_date,year_num,quarter_num,month_num,month_name)
SELECT DISTINCT TO_NUMBER(TO_CHAR(order_date,'YYYYMMDD')),order_date,
 EXTRACT(YEAR FROM order_date),TO_NUMBER(TO_CHAR(order_date,'Q')),
 EXTRACT(MONTH FROM order_date),TO_CHAR(order_date,'Month')
FROM (SELECT TO_DATE(order_date_txt,'YYYY-MM-DD') order_date FROM stg_sales)
WHERE NOT EXISTS (SELECT 1 FROM dim_date d WHERE d.date_key=TO_NUMBER(TO_CHAR(TO_DATE(stg_sales.order_date_txt,'YYYY-MM-DD'),'YYYYMMDD')));

MERGE INTO dim_product p USING (
 SELECT DISTINCT product product_id,product product_name,category FROM stg_sales
) s ON (p.product_id=s.product_id)
WHEN NOT MATCHED THEN INSERT(product_id,product_name,category) VALUES(s.product_id,s.product_name,s.category);

MERGE INTO dim_region r USING (SELECT DISTINCT region region_name FROM stg_sales) s
ON (r.region_name=s.region_name)
WHEN NOT MATCHED THEN INSERT(region_name) VALUES(s.region_name);

MERGE INTO dim_customer c USING (SELECT DISTINCT 'UNKNOWN' customer_id,'Unknown' customer_name,'Unknown' segment FROM dual) s
ON (c.customer_id=s.customer_id)
WHEN NOT MATCHED THEN INSERT(customer_id,customer_name,segment) VALUES(s.customer_id,s.customer_name,s.segment);

INSERT INTO fact_sales(order_id,order_line,date_key,product_key,region_key,customer_key,quantity,unit_price,discount_pct,sales_amount,profit_amount)
SELECT s.order_id,1,TO_NUMBER(TO_CHAR(TO_DATE(s.order_date_txt,'YYYY-MM-DD'),'YYYYMMDD')),
 p.product_key,r.region_key,c.customer_key,s.quantity,s.unit_price,s.discount,s.revenue,s.profit
FROM stg_sales s
JOIN dim_product p ON p.product_id=s.product
JOIN dim_region r ON r.region_name=s.region
JOIN dim_customer c ON c.customer_id='UNKNOWN'
WHERE NOT EXISTS (SELECT 1 FROM fact_sales f WHERE f.order_id=s.order_id AND f.order_line=1);
COMMIT;
