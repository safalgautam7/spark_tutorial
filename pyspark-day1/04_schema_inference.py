from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SchemaInference").master("local[*]").getOrCreate()

path = "data/sales.csv"

df_without_inference = spark.read.csv(
    path,
    header = True,
    inferSchema = False
)

df_with_inference = spark.read.csv(
    path,
    header = True, 
    inferSchema = True
)

print("WITHOUT INFERENCE")
df_without_inference.printSchema()

print("WITH INFERENCE")
df_with_inference.printSchema()

spark.stop()


#NOTE: quantity is inferred as invalide because , it contains invalid as value in one of the records and as a result , whole column is inferred as string. 