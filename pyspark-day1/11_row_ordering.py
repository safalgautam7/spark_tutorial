from math import fabs
from os import truncate

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("RowOrdering").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

print("FIRST 10 AS PRODUCED BY SPARK")
df.show(10, truncate = False)

print("LAST 10 AS PRODUCED BY SPARK")
for row in df.tail(10):
    print(row)

print("Earliest 10 by sales date")
df.orderBy(
    "sales_date",
    "transaction_id"
).show(10, truncate = False)

print("Latest 10 by sales date")
df.orderBy(
    df.sales_date.desc(),
    df.transaction_id.desc()
).show(10, truncate = False)

spark.stop()