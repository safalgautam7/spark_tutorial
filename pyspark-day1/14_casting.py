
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

spark.conf.set("spark.sql.ansi.enabled","false")

cast_df = df.withColumn(
    "quantity_int",
    F.col("quantity").cast("int")
)

cast_df.select(
    "transaction_id",
    "quantity",
    "quantity_int"
).filter(
    F.col("transaction_id") == "T0084"
).show()

spark.conf.set("spark.sql.ansi.enabled","true")

try:
    df.withColumn(
        "quantity_int",
        F.col("quantity").cast("int")

    ).filter(
        F.col("transaction_id") == "T0084"
    ).show()
except Exception as e:
    print("Casting failed: ", e)


spark.stop()