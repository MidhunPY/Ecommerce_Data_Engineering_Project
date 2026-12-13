create view profit_per_unit as
select product_id,product_name,category,price,cost,
(price - cost) as profit_per_unit
from products;

create view Total_Profit as
select sum(pf.profit_per_unit * oi.quantity) as Total_Profit
from profit_per_unit as pf
left join order_items as oi
on pf.product_id = oi.product_id;

create view Total_Cost as
select sum(p.cost * oi.quantity) as Total_Cost
from products as p
left join order_items oi
on p.product_id = oi.product_id;


create view Revenue as
select p.product_id, p.product_name, p.category, p.cost,p.price,oi.quantity,
(p.price*oi.quantity) as Revenue
from products as p
left join order_items as oi
on p.product_id = oi.product_id;

create view Total_Revenue as
select sum(p.price*oi.quantity) as Total_Revenue
from products as p
left join order_items as oi
on p.product_id = oi.product_id;

-- ----------------------------------------------------------------------
CREATE VIEW order_summary AS
select 
Order_id,
Customer_name,
Order_Date,
coalesce(sum(quantity),0) as Total_Quantity,
coalesce(sum(price * quantity),0) as revenue,
coalesce(sum(cost * quantity),0) as Cost,
coalesce(sum((price * quantity) - (cost * quantity)),0) as Profit,
Payment_Status,
Payment_Method
from 
ecommerce_table
group by order_id,Customer_name,
Order_Date,Payment_Status,
Payment_Method;

-- --------------------------------------------------------------------------------------

create view payment_summary as
select *,
case
   when payment_status = "success" then 1
   else 0
end as payment_completed
from Payments;

select * from payment_summary;

-- -------------------------------------------------------------
create view payment_date as
select *,
concat('D',lpad(row_number()over(order by payment_date),3,0)) as date_id
from Payments;

select * from payment_date;










