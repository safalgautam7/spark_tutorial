
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Internship-Day1")
    .master("local[*]")
    .getOrCreate()
)

print("Spark version:", spark.version)
print("Application:", spark.sparkContext.appName)
print("Master:", spark.sparkContext.master)

spark.range(5).show()

spark.stop()
