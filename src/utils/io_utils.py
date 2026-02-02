import os
from pathlib import Path
from pyspark.sql import SparkSession, DataFrame
from typing import Union

def ensure_path_exists(path: Union[str, Path]) -> Path:
    """
    Si es archivo, crea la carpeta padre.
    Devuelve el Path.
    """
    p = Path(path)
    if p.suffix:
        # Crear carpeta padre
        p.parent.mkdir(parents=True, exist_ok=True)
    else:
        # Carpeta
        p.mkdir(parents=True, exist_ok=True)
    return p

def read_csv(spark: SparkSession, path: Union[str, Path], header: bool = True, inferSchema: bool = True) -> DataFrame:
    """
    Lee un archivo CSV en un DataFrame de Spark.
    """
    path_str = str(path)
    if not os.path.exists(path_str):
        raise FileNotFoundError(f"Input path does not exist: {path_str}")
        
    return spark.read.csv(path_str, header=header, inferSchema=inferSchema)

def read_parquet(spark: SparkSession, path: Union[str, Path]) -> DataFrame:
    """
    Lee un archivo Parquet en un DataFrame de Spark.
    """
    path_str = str(path)
    # Spark read.parquet handles directory existence usually, but good to be explicit or let spark fail
    return spark.read.parquet(path_str)

def write_parquet(df: DataFrame, path: Union[str, Path], mode: str = "overwrite", partitionBy: list = None) -> None:
    """
    Escribe un DataFrame en formato Parquet.
    Asegura que el directorio de destino existe antes de escribir.
    """
    path_obj = ensure_path_exists(path)
    path_str = str(path_obj)
    
    writer = df.write.mode(mode)
    if partitionBy:
        writer = writer.partitionBy(partitionBy)
        
    writer.parquet(path_str)
