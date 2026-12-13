import mysql.connector
import os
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
         insert into orders(order_id,customer_id,order_date)values
         (%s,%s,%s) as incoming
         on duplicate key update
         order_date = orders.order_date
"""

with open(r"C:\Users\MIDHUN\OneDrive\Desktop\ecommerce-data-engineering\data\raw\orders.csv","r",newline="") as file:

    data = csv.DictReader(file)

    for row in data:
        values = (
            row["order_id"],
            row["customer_id"],
            row["order_date"]
        )

        cursor.execute(sql,values)

connection.commit()

print("Orders loaded Successfully")

cursor.close()
connection.close()