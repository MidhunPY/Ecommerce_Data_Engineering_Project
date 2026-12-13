import mysql.connector
import os

Password = os.getenv("MYSQL_PASSWORD")

if not Password:
    raise ValueError("Password not found in the environment")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    database="ecommerce",
    password=Password
)

cursor = connection.cursor()

try:
   
    query = """
        SELECT
            d.date_id,
            py.order_id,
            py.payment_id,
            py.payment_date,
            py.payment_method,
            py.Amount,
            py.payment_status
        FROM ecommerce.payments AS py
        LEFT JOIN ecommerce_warehouse.date_dim AS d
            ON d.order_date = py.payment_date
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    missing_dates = [
        row[2] for row in rows
        if row[0] is None
    ]

    if missing_dates:
        raise ValueError(
            f"Missing date_dim mappings for payment IDs: {missing_dates}"
        )

    sql = """
        INSERT INTO ecommerce_warehouse.fact_payments
        (
            date_id,
            order_id,
            payment_id,
            payment_date,
            payment_method,
            Amount,
            payment_status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s) AS incoming
        ON DUPLICATE KEY UPDATE
            date_id = incoming.date_id,
            order_id = incoming.order_id,
            payment_date = incoming.payment_date,
            payment_method = incoming.payment_method,
            Amount = incoming.Amount,
            payment_status = incoming.payment_status
    """

    for row in rows:
        cursor.execute(sql, row)

    
    connection.commit()

    print("Payments synchronized successfully!")
    print(f"Payments processed: {len(rows)}")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()
