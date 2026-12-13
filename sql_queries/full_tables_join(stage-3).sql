CREATE VIEW ecommerce_table AS
SELECT
    o.customer_id,
    c.customer_name,
    c.email,
    c.city,
    c.state,
    o.order_id,
    o.order_date,
    oi.product_id,
    oi.quantity,
    p.product_name,
    p.category,
    p.price,
    p.cost,
    py.payment_id,
    py.payment_date,
    py.payment_method,
    py.Amount,
    py.payment_status
FROM orders AS o
LEFT JOIN customers AS c
    ON o.customer_id = c.customer_id
left join order_items as oi
    on o.order_id = oi.order_id
left join products as p
    on p.product_id = oi.product_id
left join payments py    
    on py.order_id = o.order_id;

select * from ecommerce.ecommerce_table;