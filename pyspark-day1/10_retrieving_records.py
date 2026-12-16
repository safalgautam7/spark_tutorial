from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("RetrievingRecords").master("local[*]").getOrCreate()

df = spark.read.csv(
    "data/sales.csv",
    header = True,
    inferSchema = True
)

#show records
result = df.show(5)
print("type of show() method")
print(type(result))

#Retrieve one record
first_record = df.first()
print(first_record)
print(f"type of first record {type(first_record)}")

#access values inside a Row
print(first_record.product_name)
print(first_record["product_name"])

#convert a row to dictionary
print(first_record.asDict())


#Retrieve five records
five_records = df.take(5)
print(five_records)
print(type(five_records))


#Retrieve all records
all_records = df.collect()
print("type after using collect() method")
print(type(all_records))
print(len(all_records))


spark.stop()