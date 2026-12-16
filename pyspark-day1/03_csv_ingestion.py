from numpy import true_divide
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CSVIngestion").master("local[*]").getOrCreate()

path = "data/sales.csv"

#without header
df_without_header = spark.read.csv(path)

df_without_header.show(5)
print(df_without_header.columns)
print(df_without_header.count())


#with header
df_with_header = spark.read.csv(
    path,
    header = True
)

df_with_header.show(5)
print(df_with_header.columns)
print(df_with_header.count())

spark.stop()