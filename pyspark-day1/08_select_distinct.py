
from pandas.arrays import SparseArray
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SelectDistinct").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

#select specific columns
df.select(
    "product_name",
    "quantity",
    "unit_price"
).show()

#unique categories
df.select("category").distinct().show()

#unique locations 
df.select("location_name").distinct().show()

#Unique category and product combinations
df.select(
    "category",
    "product_name"
).distinct().show()

#count unique full records
print("Original rows:", df.count())
print("Distinct rows:", df.distinct().count())

spark.stop()