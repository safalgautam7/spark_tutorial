from os import truncate

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Statistics").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

#Convert quantity to integer for numerical analysis
df = df.withColumn(
    "quantity",
    col("quantity").cast("int")
)

#numerical column statistics
df.select(
    "quantity",
    "unit_price"
).describe().show()

#General dataset summary
df.summary().show(truncate = False)

#custom statistics
df.select("quantity","unit_price").summary(
"count",
"min",
"max",
"mean",
"50%"
).show()

spark.stop()

#NOTE: describe() and summary() compute summary statistics for DataFrame columns and return a new DataFrame
#summary() --> more flexibility