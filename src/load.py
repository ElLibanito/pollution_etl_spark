import findspark
findspark.init()
from pyspark.sql import SparkSession


spark = SparkSession.builder \
    .appName("PollutionETL_Load") \
    .config("spark.jars", "postgresql-42.6.0.jar") \
    .getOrCreate()


df_flat = spark.read.parquet("data/processed/pollution_cleaned.parquet")

print("Nombre de lignes à charger:", df_flat.count())
df_flat.printSchema()


pg_url = "jdbc:postgresql://localhost:5432/pollution_db"
pg_properties = {
    "user": "pollution_user",
    "password": "pollution_pass",
    "driver": "org.postgresql.Driver"
}

df_flat.write.jdbc(
    url=pg_url,
    table="mesures_pollution",
    mode="overwrite",
    properties=pg_properties
)

print("Données insérées dans PostgreSQL")
