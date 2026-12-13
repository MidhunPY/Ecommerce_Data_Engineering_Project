import os
import mysql.connector

password = os.getenv("MYSQL_PASSWORD")

print("Password variable exists:", bool(password))

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password
    )

    print("MySQL connection successful!")
    connection.close()

except mysql.connector.Error as error:
    print("Connection failed:", error)