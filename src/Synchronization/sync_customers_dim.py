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

sql ="""insert into ecommerce_warehouse.customers_dim(customer_id, customer_name, email, city, state)
          values(%s,%s,%s,%s,%s) as incoming
          on duplicate key update
          customer_name = incoming.customer_name,
          email = incoming.email,
          city = incoming.city,
          state = incoming.state
          """

query = "select customer_id, customer_name, email, city, state from ecommerce.customers" 
cursor.execute(query)  
for row in cursor.fetchall():
    values = (row[0],row[1],row[2],row[3],row[4])

    cursor.execute(sql,values)

connection.commit()

print("Customer dimension synchronized successfully!")

cursor.close()
connection.close()