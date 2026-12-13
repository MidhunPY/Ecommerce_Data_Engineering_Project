import sys
import os

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("EcommerceSparkTest")
    .master("local[*]")
    .getOrCreate()
)

data = [
    (1, "Laptop", 50000),
    (2, "Mouse", 800),
    (3, "Keyboard", 1500)
]

columns = ["product_id", "product_name", "price"]

df = spark.createDataFrame(data, columns)

df.show()

df.printSchema()

df.columns

df.count()