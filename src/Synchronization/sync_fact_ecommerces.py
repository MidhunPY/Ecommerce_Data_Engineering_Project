import mysql.connector
import os

Password = os.getenv("MYSQL_PASSWORD")

if not Password:
    raise ValueError("Password was not setted")

connection = mysql.connector.connect(
    user = "root",
    host = "localhost",
    database = "ecommerce",
    password = Password
)

cursor = connection.cursor()

sql = """insert into ecommerce_warehouse.fact_ecommerces(order_id,product_id,customer_id,date_id,quantity,price,cost,revenue,profit)
         values(%s,%s,%s,%s,%s,%s,%s,%s,%s) as incoming
         on duplicate key update
         customer_id = incoming.customer_id,
         date_id = incoming.date_id,
         quantity = incoming.quantity,
         price = incoming.price,
         cost = incoming.cost,
         revenue = incoming.revenue,
         profit = incoming.profit"""



query = """select O.order_id, oi.product_id, O.customer_id, dd.date_id, oi.quantity, p.price, p.cost,
(p.price*oi.quantity) as revenue, ((p.price*oi.quantity)-(p.cost*oi.quantity)) as profit                                                
from ecommerce.orders as O
inner join ecommerce_warehouse.date_dim as dd on O.order_date=dd.order_date
inner join ecommerce.order_items as oi on O.order_id = oi.order_id
inner join ecommerce.products AS p on p.product_id = oi.product_id"""

cursor.execute(query)

for row in cursor.fetchall():
    values = (
        row[0],row[1],row[2],row[3],row[4],
        row[5],row[6],row[7],row[8]
    )

    cursor.execute(sql,values)

connection.commit()

print("fact_ecommerces Synchronized successfully!!!!")

cursor.close()
connection.close()