import csv
import os
import mysql.connector

Password = os.getenv("MYSQL_PASSWORD")

if not Password:
    raise ValueError("MYSQL_PASSWORD is missing")

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "Ecommerce",
    password = Password
)

cursor = connection.cursor()

sql = """insert into products (product_id,product_name,category,price,cost)
         values(%s,%s,%s,%s,%s) as incoming
         on duplicate key update
         product_name = incoming.product_name,
         category = incoming.category,
         price = incoming.price,
         cost = incoming.cost"""

with open(r"C:\Users\MIDHUN\OneDrive\Desktop\ecommerce-data-engineering\data\raw\products.csv","r",newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        values = (
            row["product_id"],
            row["product_name"],
            row["category"],
            row["price"],
            row["cost"]
        )

        cursor.execute(sql,values)

connection.commit()
print("Products loaded successfully")

cursor.close()
connection.close()
