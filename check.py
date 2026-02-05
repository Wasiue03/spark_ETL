from pyspark.sql import SparkSession

#  Create SparkSession
spark = SparkSession.builder.appName("ReadAggData").getOrCreate()

#  Read aggregated Parquet data
df_agg = spark.read.parquet("/home/vboxuser/Development/spark_ETL/output/agg_sales")

#  Inspect
df_agg.show(10)
df_agg.printSchema()

#  Stop Spark
spark.stop()
