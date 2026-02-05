from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, avg

spark = SparkSession.builder.appName("ETL-Analysis").getOrCreate()

# Load saved Parquet data
df = spark.read.parquet("/home/vboxuser/Development/spark_ETL/data_parquet")

# Quick peek
print("Sample data:")
df.show(10)

# Schema
print("Schema:")
df.printSchema()

# Basic stats
print("Summary statistics:")
df.describe().show()

# Aggregate KPIs per product
agg = df.groupBy("product_id").agg(
    sum("amount").alias("total_sales"),
    avg("amount").alias("avg_sales")
)

print("Aggregated sales per product (top 10):")
agg.show(10)

# Save aggregated results to Parquet
agg.write.mode("overwrite").parquet("/home/vboxuser/Development/spark_ETL/output/agg_sales")

spark.stop()
