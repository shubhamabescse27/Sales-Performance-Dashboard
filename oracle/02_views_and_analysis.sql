CREATE OR REPLACE VIEW vw_sales_kpis AS
SELECT COUNT(DISTINCT order_id) total_orders, SUM(quantity) total_units,
 SUM(sales_amount) total_sales, SUM(NVL(profit_amount,0)) total_profit,
 CASE WHEN SUM(sales_amount)=0 THEN 0 ELSE SUM(NVL(profit_amount,0))/SUM(sales_amount) END profit_margin
FROM fact_sales;

-- Monthly trend
SELECT d.year_num,d.month_num,d.month_name,SUM(f.sales_amount) monthly_sales
FROM fact_sales f JOIN dim_date d ON d.date_key=f.date_key
GROUP BY d.year_num,d.month_num,d.month_name ORDER BY d.year_num,d.month_num;

-- Top 10 products using analytic ranking
SELECT product_name,total_sales,sales_rank FROM (
 SELECT p.product_name,SUM(f.sales_amount) total_sales,
 DENSE_RANK() OVER(ORDER BY SUM(f.sales_amount) DESC) sales_rank
 FROM fact_sales f JOIN dim_product p ON p.product_key=f.product_key
 GROUP BY p.product_name
) WHERE sales_rank<=10 ORDER BY sales_rank,product_name;

-- Regional performance
SELECT r.region_name,SUM(f.sales_amount) revenue,SUM(NVL(f.profit_amount,0)) profit,
 COUNT(DISTINCT f.order_id) orders
FROM fact_sales f JOIN dim_region r ON r.region_key=f.region_key
GROUP BY r.region_name ORDER BY revenue DESC;

-- Category contribution
SELECT p.category,SUM(f.sales_amount) revenue,
 ROUND(100*SUM(f.sales_amount)/NULLIF(SUM(SUM(f.sales_amount)) OVER(),0),2) revenue_pct
FROM fact_sales f JOIN dim_product p ON p.product_key=f.product_key
GROUP BY p.category ORDER BY revenue DESC;
