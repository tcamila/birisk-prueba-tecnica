from pyspark.sql import DataFrame
from pyspark.sql.functions import col, trim, upper, when
from typing import List

def normalize_str(column_name: str):
    """
    Retorna una Column expression que trims y upper-cases the string.
    Maneja nulls estrictamente (el resultado es null si la entrada es null).
    """
    # pyspark.sql.functions.trim and upper propagate nulls automatically
    return trim(upper(col(column_name)))

def normalize_many(df: DataFrame, cols: List[str]) -> DataFrame:
    """
    Aplica normalize_str a una lista de columnas en el DataFrame.
    """
    for c in cols:
        if c in df.columns:
            df = df.withColumn(c, normalize_str(c))
    return df

def assert_no_duplicate_columns(df: DataFrame) -> None:
    """
    Lanza una excepción específica si el DataFrame tiene columnas duplicadas (insensibles a mayúsculas y minúsculas).
    """
    cols = [c.lower() for c in df.columns]
    if len(cols) != len(set(cols)):
        # Buscar duplicados para el mensaje de error
        seen = set()
        duplicates = set()
        for c in cols:
            if c in seen:
                duplicates.add(c)
            seen.add(c)
        raise ValueError(f"COLUMN_ALREADY_EXISTS: Duplicate columns found: {duplicates}")
