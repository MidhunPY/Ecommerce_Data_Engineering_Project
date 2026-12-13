import os
import csv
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

sql = """ insert into customers(customer_id,customer_name,email,city,state)
          values (%s,%s,%s,%s,%s) as incoming
          on duplicate key update
          customer_name = incoming.customer_name,
          email = incoming.email,
          city = incoming.city,
          state = incoming.state"""

with open(r"C:\Users\MIDHUN\OneDrive\Desktop\ecommerce-data-engineering\data\raw\customers.csv","r",newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:
        values = (
            row["customer_id"],
            row["customer_name"],
            row["email"],
            row["city"],
            row["state"]
        )

        cursor.execute(sql,values)

connection.commit()

print("CSV data inserted successfully!")

cursor.close()
connection.close()
     