import mysql.connector
import os

Password = os.getenv("Mysql_Password")

if not Password:
    raise ValueError("Password not in the environment")
else:
    print("password in the env")

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "ecommerce",
    password = Password
)

cursor = connection.cursor()

sql = """insert into ecommerce_warehouse.products_dim(product_id,product_name,category) 
         values (%s,%s,%s) as incoming
         on duplicate key update
         product_name = incoming.product_name,
         category = incoming.category
        """

query = "select product_id,product_name,category from ecommerce.products"

cursor.execute(query)

for row in cursor.fetchall():

    values = (row[0],row[1],row[2])

    cursor.execute(sql,values)

connection.commit()
print("Products_dim is synchronized successfully")

cursor.close()
connection.close()

