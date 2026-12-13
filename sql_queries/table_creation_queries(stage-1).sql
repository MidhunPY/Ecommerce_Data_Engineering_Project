use Ecommerce;

CREATE TABLE orders(
    order_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10),
    order_date DATE
);

CREATE TABLE customers(
customer_id VARCHAR(10) PRIMARY KEY,
customer_name VARCHAR(100),
email VARCHAR(30),
city VARCHAR(30),
state VARCHAR(30)
);

create table products(
product_id varchar(10) primary key,
product_name varchar(30),
category varchar(50),
price decimal (10,2),
cost decimal (10,2)
);

create table order_items(
 order_id VARCHAR(10) ,
 product_id varchar(10) ,
 quantity int,
 PRIMARY KEY (order_id, product_id),	
 foreign key(order_id) references orders(order_id),
 foreign key(product_id) references products(product_id)
);


alter table orders
add constraint
foreign key(customer_id)
references customers(customer_id);

create table payments(
payment_id varchar(10) primary key,
order_id varchar(10) unique,
payment_date date,
payment_method varchar(30),
Amount decimal(10,2),
payment_status varchar(30),
foreign key (order_id) references orders(order_id)
);





