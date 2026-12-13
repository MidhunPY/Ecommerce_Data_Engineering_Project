select * from orders;
select * from customers;
select * from products;
select * from order_items;
select * from payments;
select * from ecommerce_warehouse.Fact_payments;
select * from ecommerce_warehouse.date_dim;
select * from payments;
use ecommerce_warehouse;

use ecommerce;


select * from ecommerce_warehouse.customers_dim;
select * from ecommerce_warehouse.date_dim;
select * from ecommerce_warehouse.products_dim;
select * from ecommerce_warehouse.fact_ecommerces;
select * from ecommerce_warehouse.Fact_payments;


DESCRIBE customers_dim;
DESCRIBE products_dim;
DESCRIBE ecommerce_warehouse.date_dim;
DESCRIBE fact_ecommerces;


DESCRIBE ecommerce_warehouse.fact_payments;


describe products;
describe payments;	
describe customers;
describe order_items;
describe orders;

delete from products
where product_id in ('P011','P012');


select d.date_id,d.order_date,py.*
from ecommerce_warehouse.date_dim as d
left join ecommerce.payments as py
on d.order_date = py.payment_date
where payment_id is not null;






