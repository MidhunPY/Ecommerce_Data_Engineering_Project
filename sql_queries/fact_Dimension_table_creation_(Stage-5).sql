create table ecommerce_warehouse.customers_dim as
select customer_id,customer_name,email,city,state
from ecommerce.customers;

-- ---------------------------------------------------------------------

create table ecommerce_warehouse.products_dim as
select product_id, product_name, category
from ecommerce.products;

-- ---------------------------------------------------------------------

create table ecommerce_warehouse.date_dim as
select concat('D',lpad(row_number()over(order by order_date),3,0)) as date_id,
order_date,day(order_date) as ordered_day,
month(order_date) as ordered_month, 
year(order_date) as ordered_year
from ecommerce.orders;
-- ---------------------------------------------------------------------
create table ecommerce_warehouse.Fact_payments as
select order_id,date_id,payment_id, payment_date, payment_method,
Amount, payment_status
from ecommerce.payment_date;
-- -----------------------------------------------------------------
CREATE TABLE fact_ecommerces AS
SELECT
    e.order_id,
    e.product_id,
    e.customer_id,
    d.date_id,
    e.quantity,
    e.price,
    e.cost,
    e.price * e.quantity AS revenue,
    (e.price - e.cost) * e.quantity AS profit
FROM ecommerce.ecommerce_table AS e
JOIN ecommerce_warehouse.date_dim AS d
    ON DATE(e.order_date) = d.order_date
where e.product_id is not null;
















