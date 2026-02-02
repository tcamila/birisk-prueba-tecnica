import sys
import os
from datetime import datetime, timezone
from pathlib import Path
from pyspark.sql.functions import lit, col, size, coalesce, array, concat, when, trim

# Add project root para importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.config.spark_config import get_spark
from src.utils.io_utils import read_parquet, write_parquet, ensure_path_exists
from src.utils.transform_utils import normalize_many, assert_no_duplicate_columns, normalize_str
from src.utils.dq_utils import build_dq_reason

def main():
    spark = get_spark("SilverTransform")
    
    # Rutas
    base_dir = Path(__file__).resolve().parent.parent.parent
    bronze_dir = base_dir / "data" / "bronze"
    silver_dir = base_dir / "data" / "silver"
    quarantine_dir = base_dir / "data" / "silver_quarantine"
    
    # Entradas
    bronze_credit_path = bronze_dir / "credit_events"
    bronze_region_path = bronze_dir / "region_reference"
    
    # Output paths
    silver_credit_path = silver_dir / "credit_events_enriched"
    silver_region_clean_path = silver_dir / "region_reference_clean"
    silver_quarantine_path = quarantine_dir / "credit_events"
    
    # Hora de ejecución
    loaded_at = datetime.now(timezone.utc).isoformat()
    print(f"[{loaded_at}] Starting Silver Transformation...")
    
    print("Processing Region Reference...")
    df_region = read_parquet(spark, bronze_region_path)
    
    # Normalizar texto
    region_str_cols = ["region", "macro_region", "risk_segment"]
    df_region = normalize_many(df_region, region_str_cols)
    
    # Remove duplicates por región
    df_region = df_region.dropDuplicates(["region"])
    
    # Add load time
    df_region = df_region.withColumn("silver_loaded_at", lit(loaded_at))
    
    # Guardar tabla limpia
    write_parquet(df_region, silver_region_clean_path)
