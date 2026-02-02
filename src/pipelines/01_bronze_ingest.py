import sys
import os
from datetime import datetime, timezone
from pathlib import Path
from pyspark.sql.functions import lit

# Agregamos la carpeta raíz al sys.path para poder importar desde src

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.config.spark_config import get_spark
from src.utils.io_utils import read_csv, write_parquet, ensure_path_exists

def main():
    spark = get_spark("BronzeIngest")
    
    # Ajustar rutas
    base_dir = Path(__file__).resolve().parent.parent.parent
    input_dir = base_dir / "data" / "input"
    bronze_dir = base_dir / "data" / "bronze"
    
    # Archivos entrada
    credit_csv = input_dir / "credit_events.csv"
    region_csv = input_dir / "region_reference.csv"
    
    # Output
    credit_out = bronze_dir / "credit_events"
    region_out = bronze_dir / "region_reference"
    
    # Timestamp
    loaded_at = datetime.now(timezone.utc).isoformat()
    
    print(f"[{loaded_at}] Starting Bronze Ingestion...")
    
    # Credit events
    try:
        print(f"Reading {credit_csv}...")
        df_credit = read_csv(spark, credit_csv)
        
        df_credit = df_credit.withColumn("bronze_source_file", lit("credit_events.csv")) \
                             .withColumn("bronze_loaded_at", lit(loaded_at))
        
        count_credit = df_credit.count()
        print(f"Writing {count_credit} rows to {credit_out}...")
        write_parquet(df_credit, credit_out)
        
    except Exception as e:
        print(f"Error processing credit_events: {e}")
        raise e

    #  Procesar referencia de región
    try:
        print(f"Reading {region_csv}...")
        df_region = read_csv(spark, region_csv)
        df_region = df_region.withColumn("bronze_source_file", lit("region_reference.csv")) \
                             .withColumn("bronze_loaded_at", lit(loaded_at))
        
        count_region = df_region.count()
        print(f"Writing {count_region} rows to {region_out}...")
        write_parquet(df_region, region_out)
        
    except Exception as e:
        print(f"Error processing region_reference: {e}")
        raise e
        
    print(f"[{datetime.now(timezone.utc).isoformat()}] Bronze Ingestion Completed.")
    spark.stop()

if __name__ == "__main__":
    main()
