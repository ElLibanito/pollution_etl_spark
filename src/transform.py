import findspark
findspark.init()
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode, to_timestamp


spark = SparkSession.builder \
    .appName("PollutionETL_Transform") \
    .config("spark.jars", "postgresql-42.6.0.jar") \
    .getOrCreate()


df_json = spark.read.json("data/raw/openaq_paris.json")

df_raw = df_json.select(explode("results").alias("result")).select("result.*")

df_raw.printSchema()

df_flat = (
    df_raw
    .withColumn("datetime_from", to_timestamp(col("period.datetimeFrom.utc")))
    .withColumn("datetime_to", to_timestamp(col("period.datetimeTo.utc")))
    .withColumn("parameter_name", col("parameter.name"))
    .withColumn("parameter_unit", col("parameter.units"))
    .withColumn("value", col("value").cast("double"))
    .select("datetime_from", "datetime_to", "parameter_name", "parameter_unit", "value")
    .na.drop(subset=["datetime_from", "value"])
    .dropDuplicates()
)

df_flat.show(5)

df_flat.write.mode("overwrite").parquet("data/processed/pollution_cleaned.parquet")
print("Données transformées sauvegardées dans data/processed/pollution_cleaned.parquet")
