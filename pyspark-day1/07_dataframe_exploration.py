from os import truncate

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DataExploration").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

#Display first 10 records
df.show(10)

#display without truncation 
df.show(10, truncate = False)

#total rows 
print("Rows:", df.count())

#total columns 
print("Columns:", len(df.columns))

#columns names
print(df.columns)

#column names and data types
print(df.dtypes)

#display schema 
df.printSchema()

spark.stop()