from pyspark.sql import SparkSession

from pyspark.sql.types import (
    StructType, 
    StructField,
    StringType,
    IntegerType,
    DoubleType,
    DateType
)

spark = SparkSession.builder.appName("ExplicitSchema").master("local[*]").getOrCreate()

schema = StructType([
    StructField("transaction_id", StringType(), True),
    StructField("product_id", StringType(), True),
    StructField("product_name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("location_id", StringType(), True),
    StructField("location_name", StringType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("unit_price", DoubleType(), True),
    StructField("sales_date", DateType(), True),
    StructField("supplier_id", StringType(), True)
])

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    schema = schema
)

df.show(10, truncate = False)
df.printSchema()

#investigate teh invalide quantity
df.filter(df.transaction_id == "T0084").show()

spark.stop()