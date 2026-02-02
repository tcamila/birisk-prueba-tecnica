import sys
import os
import matplotlib.pyplot as plt
from pathlib import Path

# Add project root para importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.config.spark_config import get_spark
from src.utils.io_utils import read_parquet, ensure_path_exists

def generate_placeholder(output_path: Path, title: str):
    """Creates an empty image when there is no data."""
    plt.figure(figsize=(10, 6))
    plt.text(0.5, 0.5, f"No data available for\n{title}", 
             horizontalalignment='center', verticalalignment='center', fontsize=14)
    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Generated placeholder for {output_path.name}")

def main():
    spark = get_spark("GenerateCharts")
    
    # Rutas
    base_dir = Path(__file__).resolve().parent.parent.parent
    gold_dir = base_dir / "data" / "gold"
    
    # Carpeta reportes
    report_dir = base_dir / "data" / "reports"
    ensure_path_exists(report_dir)
    
    print(f"Generating charts to {report_dir}...")
    
    print("Generating principal_by_region.png...")
    df_region_spark = read_parquet(spark, gold_dir / "kpi_by_region")
    output_path = report_dir / "principal_by_region.png"
    
    # Convert to Pandas solo si hay datos
    if df_region_spark.limit(1).count() > 0:
        df_region = df_region_spark.toPandas()
        df_region = df_region.sort_values("total_principal", ascending=False).head(10)
    
    # Generar gráfico
        plt.figure(figsize=(10, 6))
        plt.bar(df_region["region"], df_region["total_principal"], color='skyblue')
        plt.title("Total Principal by Region (Top 10)")
        plt.xlabel("Region")
        plt.ylabel("Total Principal")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    else:
        generate_placeholder(output_path, "Total Principal by Region")

    # Tasa morosidad por producto   
    print("Generating delinquency_by_product.png...")
    df_product_spark = read_parquet(spark, gold_dir / "kpi_by_product")
    output_path = report_dir / "delinquency_by_product.png"
    
    # Convert to Pandas solo si hay datos
    if df_product_spark.limit(1).count() > 0:
        df_product = df_product_spark.toPandas()
        plt.figure(figsize=(10, 6))
        plt.bar(df_product["product_type"], df_product["delinquency_rate"], color='salmon')
        plt.title("Delinquency Rate by Product")
        plt.xlabel("Product")
        plt.ylabel("Delinquency Rate")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    else:
        generate_placeholder(output_path, "Delinquency Rate by Product")

 
    # Eventos por Mes

    print("Generating events_by_month.png...")
    df_month_spark = read_parquet(spark, gold_dir / "kpi_by_month")
    output_path = report_dir / "events_by_month.png"
    
    if df_month_spark.limit(1).count() > 0:
        df_month = df_month_spark.toPandas()
        df_month = df_month.sort_values("month")
        
        plt.figure(figsize=(10, 6))
        plt.plot(df_month["month"], df_month["total_events"], marker='o', linestyle='-', color='green')
        plt.title("Total Events by Month")
        plt.xlabel("Month")
        plt.ylabel("Events")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    else:
        generate_placeholder(output_path, "Total Events by Month")

    print("Charts generation done.")
    spark.stop()

if __name__ == "__main__":
    main()
