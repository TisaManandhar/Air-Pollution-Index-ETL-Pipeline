import sys
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import trim

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python transform/execute.py <input-folder> <transformed-folder>")
        sys.exit(1)

    input_dir = Path(sys.argv[1]).expanduser().resolve()
    out_dir = Path(sys.argv[2]).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    csvs = list(input_dir.glob("*.csv"))
    if not csvs:
        print(f"❌ No CSV found in {input_dir}")
        sys.exit(1)

    spark = SparkSession.builder.appName("ETL-Transform").getOrCreate()
    try:
        df = spark.read.csv(str(csvs[0]), header=True, inferSchema=True)
        for c in df.columns:
            df = df.withColumn(c, trim(df[c]))
        df = df.dropna(how="all")
        target = out_dir / "biomes_parquet"
        df.write.mode("overwrite").parquet(str(target))
        print(f"✅ Transform: wrote parquet -> {target}")
    finally:
        spark.stop()
