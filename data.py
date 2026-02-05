from pyspark.sql import SparkSession
from pyspark.sql.functions import rand, expr

spark = SparkSession.builder.appName("ETL-Test").getOrCreate()

# Generate synthetic dataset (one-time)
df = spark.range(0, 10_000_000) \
    .withColumn("customer_id", expr("id % 100000")) \
    .withColumn("product_id", expr("id % 1000")) \
    .withColumn("amount", rand()*500)

# Save to Parquet (persistent)
df.write.mode("overwrite").parquet("/home/vboxuser/Development/spark_ETL/data_parquet")

spark.stop()
