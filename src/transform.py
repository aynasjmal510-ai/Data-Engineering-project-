from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode, lit
import os
import glob

RAW_DATA_DIR = "data/raw"
PROCESSED_DATA_DIR = "data/processed"

def transform_data():
    spark = SparkSession.builder \
        .appName("WeatherDataTransformation") \
        .getOrCreate()

    # Read all JSON files from raw directory
    json_files = glob.glob(os.path.join(RAW_DATA_DIR, "*.json"))
    if not json_files:
        print("No raw data found to transform.")
        return

    df = spark.read.option("multiLine", "true").json(json_files)

    # Extract hourly data
    # The structure is: hourly: { time: [], temperature_2m: [], ... }
    # We want to flatten this into rows
    
    # First, let's select the city and the hourly arrays
    hourly_df = df.select(
        col("city"),
        col("ingestion_timestamp"),
        col("hourly.time").alias("time_array"),
        col("hourly.temperature_2m").alias("temp_array"),
        col("hourly.relativehumidity_2m").alias("humidity_array")
    )

    # To flatten multiple arrays in sync, we can use arrays_zip (Spark 2.4+)
    from pyspark.sql.functions import arrays_zip
    
    zipped_df = hourly_df.withColumn("zipped", arrays_zip("time_array", "temp_array", "humidity_array")) \
        .withColumn("exploded", explode("zipped")) \
        .select(
            col("city"),
            col("ingestion_timestamp"),
            col("exploded.time_array").alias("forecast_time"),
            col("exploded.temp_array").alias("temperature"),
            col("exploded.humidity_array").alias("humidity")
        )

    # Save as Parquet (Big Data standard)
    output_path = os.path.join(PROCESSED_DATA_DIR, "weather_hourly_parquet")
    zipped_df.write.mode("overwrite").parquet(output_path)
    
    print(f"Transformation complete. Processed data saved to {output_path}")
    zipped_df.show(10)
    
    spark.stop()

if __name__ == "__main__":
    transform_data()
