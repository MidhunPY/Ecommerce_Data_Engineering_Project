alter table customers_dim
add primary key(customer_id);

alter table products_dim
add primary key(product_id);

alter table date_dim
add primary key(date_id);

alter table fact_ecommerces
add constraint fk_customers
foreign key(customer_id)
references customers_dim(customer_id);

alter table fact_ecommerces
add constraint fk_products
foreign key(product_id)
references products_dim(product_id);

alter table fact_ecommerces
add constraint fk_dates
foreign key(date_id)
references date_dim(date_id);

alter table fact_payments
add primary key(payment_id);

alter table fact_payments
add constraint fk_payment
foreign key(date_id) 
references date_dim(date_id);

ALTER TABLE fact_ecommerces
ADD PRIMARY KEY (order_id, product_id);




