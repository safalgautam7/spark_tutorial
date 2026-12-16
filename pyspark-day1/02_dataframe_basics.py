from pyspark.sql import SparkSession

import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = SparkSession.builder.appName("DataFrameBasics").master("local[*]").getOrCreate()

data = [
    ("Shampoo", 24, 450.0),
    ("Tea", 17, 200.0),
    ("Milk", 8, 80.0)
]

columns = ["product_name", "quantity", "unit_price"]

df = spark.createDataFrame(data, columns)

df.show()
df.printSchema()

print(type(df))
print(df.columns)
print(df.dtypes)

spark.stop()