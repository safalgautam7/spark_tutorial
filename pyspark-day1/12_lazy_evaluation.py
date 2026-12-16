from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("LazyEvaluation").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

result = (
    df.select("product_name", "unit_price")
    .filter("unit_price > 100")

)

#Inspect the execution plan 
result.explain()

#Trigger execution
result.show()

spark.stop()