
import mysql.connector
import os

Password = os.getenv("Mysql_Password")

if not Password:
    raise ValueError("Password not in the environment")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    database="ecommerce",
    password=Password
)

cursor = connection.cursor()

try:
    query = """
        SELECT DISTINCT order_date
        FROM ecommerce.orders
        WHERE order_date IS NOT NULL
        ORDER BY order_date
    """

    cursor.execute(query)
    order_dates = [row[0] for row in cursor.fetchall()]

  
    cursor.execute("""
        SELECT COALESCE(MAX(CAST(SUBSTRING(date_id, 2) AS UNSIGNED)), 0)
        FROM ecommerce_warehouse.date_dim
    """)

    next_id = int(cursor.fetchone()[0]) + 1

    for order_date in order_dates:
        cursor.execute(
            """
            SELECT date_id
            FROM ecommerce_warehouse.date_dim
            WHERE order_date = %s
            """,
            (order_date,)
        )

        existing_date = cursor.fetchone()

        if existing_date:
            continue

        date_id = f"D{next_id:03d}"

        cursor.execute(
            """
            INSERT INTO ecommerce_warehouse.date_dim
            (date_id, order_date, ordered_day, ordered_month, ordered_year)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                date_id,
                order_date,
                order_date.day,
                order_date.month,
                order_date.year
            )
        )

        next_id += 1

    connection.commit()
    print("Date_dim synchronized successfully!")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()

