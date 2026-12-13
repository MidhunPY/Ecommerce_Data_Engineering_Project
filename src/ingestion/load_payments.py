import json
import os
import mysql.connector

Password =  os.getenv("MYSQL_PASSWORD")

if not Password:
    raise ValueError("MYSQL_PASSWORD is missing")

connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        database = "Ecommerce",
        password = Password     
)

cursor = connection.cursor()

sql = """
       insert into payments(payment_id, order_id, payment_date,	payment_method,	amount,	payment_status)
       values(%s,%s,%s,%s,%s,%s) as incoming
       on duplicate key update
       payment_date = incoming.payment_date,
       payment_method = incoming.payment_method,
       amount = incoming.amount,
       payment_status = incoming.payment_status
"""

with open(r"C:\Users\MIDHUN\OneDrive\Desktop\ecommerce-data-engineering\data\raw\payments.json","r",newline="") as file:

    data = json.load(file)

    for row in data:
        values = (row["payment_id"],row["order_id"],row["payment_date"],
                  row["payment_method"],row["amount"],row["payment_status"]
                  )
        
        cursor.execute(sql,values)  
        
connection.commit()
print("payment loaded sucessfully")
cursor.close()
connection.close()
