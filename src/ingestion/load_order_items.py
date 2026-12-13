import os
import mysql.connector
import csv

Password = os.getenv("MYSQL_PASSWORD")

if not Password:
    raise ValueError("MYSQL_PASSWORD is missing")

connection = mysql.connector.connect(
    user = "root",
    host = "localhost",
    database = "ecommerce",
    password = Password
    )

cursor = connection.cursor()

sql = """
         insert into order_items(order_id,product_id,quantity)
         values (%s,%s,%s) as incoming
         on duplicate key update
         quantity = incoming.quantity
"""

with open(r"C:\Users\MIDHUN\OneDrive\Desktop\ecommerce-data-engineering\data\raw\order_items.csv","r",newline="")as file:

    data = csv.DictReader(file)

    for row in data:

        values = (
            row["order_id"],
            row["product_id"],
            row["quantity"],
        )

        cursor.execute(sql,values)

connection.commit()

print("order_items loaded successfully")

cursor.close()

connection.close()
