from pyspark.sql import DataFrame
from pyspark.sql.functions import col, when, array, lit, array_remove, concat

def build_dq_reason(df: DataFrame) -> DataFrame:
    """
    Si la fila está bien, queda vacío.
    Si la fila está mal, queda con el mensaje de error.
    Rules:
    - números válidos para principal, installment, balance, rates, term y past_due
    """
    
    # Funcion para crear los mensajes 
    def rule(condition, message):
        return when(condition, lit(message)).otherwise(lit(None))

    dq_col = array(
        rule(col("event_id").isNull(), "event_id is null"),
        rule(col("event_time").isNull(), "event_time is null"),
        rule(col("loan_id").isNull(), "loan_id is null"),
        rule(col("customer_id").isNull(), "customer_id is null"),
        
        rule(col("principal_amount") < 0, "principal_amount < 0"),
        rule(col("installment_amount") < 0, "installment_amount < 0"),
        rule(col("outstanding_balance") < 0, "outstanding_balance < 0"),
        
        rule((col("interest_rate") < 0) | (col("interest_rate") > 1), "interest_rate out of range [0,1]"),
        
        rule(col("term_months") < 0, "term_months < 0"),
        rule(col("days_past_due") < 0, "days_past_due < 0")
    )
    
    # Remove nulls
    return df.withColumn("dq_reason", array_remove(dq_col, None))
