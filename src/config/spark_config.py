import logging
import os
import sys
from pyspark.sql import SparkSession

def get_spark(app_name: str) -> SparkSession:
    """
     Crea o reutiliza una SparkSession con configuración local estándar.
    """
    os.environ['PYSPARK_PYTHON'] = sys.executable
    os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
    
    spark = (SparkSession.builder
             .appName(app_name)
             .master("local[*]")
             .config("spark.sql.session.timeZone", "UTC")
             .getOrCreate())

    spark.sparkContext.setLogLevel("WARN")
    
    return spark
