import sys
import os
import glob
from pathlib import Path
from pyspark.sql.functions import col, count, when

# Add project root para importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.config.spark_config import get_spark
from src.utils.io_utils import read_parquet
from src.utils.transform_utils import assert_no_duplicate_columns

def main():
    print("Initializing Validation...")
    spark = get_spark("PipelineValidation")
    
    # Rutas
    base_dir = Path(__file__).resolve().parent.parent.parent
    data_dir = base_dir / "data"
    
    # Revisar carpetas
    required_folders = [
        data_dir / "bronze" / "credit_events",
        data_dir / "bronze" / "region_reference",
        data_dir / "silver" / "credit_events_enriched",
        data_dir / "silver" / "region_reference_clean",
        data_dir / "gold",
        data_dir / "reports"
    ]
    
    print("\n--- 1. Checking folders ---")
    for folder in required_folders:
        if not folder.exists():
            print(f"[ERROR] Missing folder: {folder}")
            sys.exit(1)
        # Revisar si está vacío
        if not any(folder.iterdir()):
             print(f"[ERROR] Folder is empty: {folder}")
             sys.exit(1)
        print(f"[OK] Found {folder.name}")

    # Validar tablas
    print("\n--- 2. Validating DataFrames (rows & schema) ---")
    
    datasets = [
        ("Bronze Credit", data_dir / "bronze" / "credit_events"),
        ("Bronze Region", data_dir / "bronze" / "region_reference"),
        ("Silver Credit Enriched", data_dir / "silver" / "credit_events_enriched"),
        ("Silver Region Clean", data_dir / "silver" / "region_reference_clean"),
        ("Gold KPI Region", data_dir / "gold" / "kpi_by_region")
    ]

    for name, path in datasets:
        try:
            df = read_parquet(spark, path)
            
            # Contar filas
            row_count = df.count()
            if row_count == 0:
                print(f"[ERROR] {name} has 0 rows.")
                sys.exit(1)
            
            # Revisar columnas duplicadas
            assert_no_duplicate_columns(df)
            
            print(f"[OK] {name}: {row_count} rows. Schema ok.")
            
        except Exception as e:
            print(f"[ERROR] Failed checking {name} at {path}: {e}")
            sys.exit(1)

    # Revisar nulls importantes
    print("\n--- 3. Checking critical nulls in Silver Credit ---")
    silver_credit_path = data_dir / "silver" / "credit_events_enriched"
    df_silver = read_parquet(spark, silver_credit_path)
    
    critical_cols = ["event_id", "loan_id", "customer_id", "region"]
    
    # No deben tener null
    for c in critical_cols:
        null_count = df_silver.filter(col(c).isNull()).count()
        if null_count > 0:
            print(f"[ERROR] Found {null_count} NULLs in '{c}'")
            sys.exit(1)
        else:
            print(f"[OK] No nulls in '{c}'")

    # Revisar reportes
    print("\n--- 4. Checking report generation ---")
    report_dir = data_dir / "reports"
    png_files = list(report_dir.glob("*.png"))
    
    if len(png_files) < 3:
        print(f"[ERROR] Expected at least 3 PNG reports, found {len(png_files)}")
        sys.exit(1)
    else:
        print(f"[OK] Found {len(png_files)} PNG reports.")

    print("\nResult: All validations passed.")
    spark.stop()

if __name__ == "__main__":
    main()
