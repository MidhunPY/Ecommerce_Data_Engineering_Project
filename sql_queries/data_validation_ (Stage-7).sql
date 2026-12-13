select count(*) as total_cus from customers_dim;

select count(*) as total_products from products_dim;

select count(*) from date_dim;

SELECT COUNT(*) AS total_sales FROM fact_ecommerces; 

select count(*) as total_cus from fact_payments;

select sum(revenue) as total_revenue from fact_ecommerces;

select sum(profit) as total_profit from fact_ecommerces;

SELECT payment_id,COUNT(*) AS payment_count FROM fact_payments
GROUP BY payment_id
HAVING COUNT(*) > 1;

select * from ecommerce_warehouse.fact_ecommerces;





