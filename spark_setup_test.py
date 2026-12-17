import sys
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable


spark = (
    SparkSession.builder
    .appName("EcommerceSparkTest")
    .master("local[*]")
    .getOrCreate()
)

data = [
    (1, "Laptop", 50000),
    (2, "Mouse", 800),
    (3, "Laptop", 50000),
    (4, "Keyboard", 1500),
    (5, "Mouse", 800)
]

columns = ["product_id", "product_name", "price"]

df = spark.createDataFrame(data, columns)

# FILTER
# df.filter("price>1000").show()
# df.filter("price<=1500").show()
# df.filter("price>1000" and "product_id=3")

# ADD COlUMN
# df = df.withColumn("GST",col("price")*0.18)
# df = df.withColumn("Total_Price",col("GST")+col("price"))

# Drop COLUMN
# df = df.drop("GST", "Total_Price")

# Unique row
# df.distinct().show()

# DROP DUPLICATE
# df = df.dropDuplicates()
# df = df.dropDuplicates(["product_name"])

# Order BY

df = df.orderBy("product_name","price",ascending=[True,False]).show()







