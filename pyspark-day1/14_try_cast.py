
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("CastingPractice")
    .master("local[*]")
    .getOrCreate()
)

df = spark.read.csv("data/sales.csv",
                    header= True,
                    inferSchema = False
                    )


df.printSchema()

spark.conf.set("spark.sql.ansi.enabled","true")

converted_df = df.withColumn(
    "quantity_int",
    F.expr("TRY_CAST(quantity as INT)")
)

converted_df.filter(
    F.col("transaction_id") == "T0084"
).select(
    "transaction_id",
    "quantity",
    "quantity_int"
).show()


spark.stop()