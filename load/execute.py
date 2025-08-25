import os, sys
from pathlib import Path
from pyspark.sql import SparkSession
from dotenv import load_dotenv

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python load/execute.py <transformed-folder>")
        sys.exit(1)

    load_dotenv()
    PG_USER = os.getenv("PG_USER", "postgres")
    PG_PASSWORD = os.getenv("PG_PASSWORD", "password123")
    PG_DATABASE = os.getenv("PG_DATABASE", "postgres")
    PG_HOST = os.getenv("PG_HOST", "localhost")
    PG_PORT = os.getenv("PG_PORT", "5432")

    parquet_dir = Path(sys.argv[1]).expanduser().resolve() / "biomes_parquet"
    if not parquet_dir.exists():
        print(f"❌ Parquet folder not found: {parquet_dir}")
        sys.exit(1)

    spark = SparkSession.builder.appName("ETL-Load").getOrCreate()
    try:
        df = spark.read.parquet(str(parquet_dir))
        jdbc_url = f"jdbc:postgresql://{PG_HOST}:{PG_PORT}/{PG_DATABASE}"
        props = {"user": PG_USER, "password": PG_PASSWORD, "driver": "org.postgresql.Driver"}
        df.write.jdbc(url=jdbc_url, table="biomes", mode="overwrite", properties=props)
        print("✅ Load: wrote dataframe to PostgreSQL table 'biomes'")
    finally:
        spark.stop()
