import logging

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count


# =========================================================
# CONFIGURACIÓN DE LOGS
# =========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================================================
# CREAR SPARK SESSION
# =========================================================

spark = SparkSession.builder \
    .appName("EcommerceAnalytics") \
    .getOrCreate()


# =========================================================
# PROCESO PRINCIPAL ETL
# =========================================================

try:

    # -----------------------------------------------------
    # INICIO ETL
    # -----------------------------------------------------

    logging.info(
        "Iniciando proceso ETL..."
    )

    # -----------------------------------------------------
    # LEER DATOS RAW DESDE S3
    # -----------------------------------------------------

    logging.info(
        "Leyendo archivos JSON desde S3..."
    )

    df = spark.read \
        .option("multiline", "true") \
        .json(
            "s3a://ecommerce-data-lake-airflow/raw/products/*.json"
        )

    # -----------------------------------------------------
    # VALIDACIÓN DATAFRAME
    # -----------------------------------------------------

    logging.info(
        "Schema del DataFrame:"
    )

    df.printSchema()

    logging.info(
        "Primeros 5 registros:"
    )

    df.show(
        5,
        truncate=False
    )

    # -----------------------------------------------------
    # TRANSFORMACIÓN / ANALYTICS
    # -----------------------------------------------------

    logging.info(
        "Calculando analytics por categoría..."
    )

    result = df.groupBy(
        "category"
    ).agg(

        count("*").alias(
            "total_products"
        ),

        avg("price").alias(
            "avg_price"
        )
    )

    # -----------------------------------------------------
    # MOSTRAR RESULTADO
    # -----------------------------------------------------

    logging.info(
        "Resultado agregado:"
    )

    result.show(
        truncate=False
    )

    # -----------------------------------------------------
    # GUARDAR RESULTADOS PROCESADOS
    # -----------------------------------------------------

    logging.info(
        "Guardando resultados en formato Parquet..."
    )

    result.write \
        .mode("overwrite") \
        .parquet(
            "s3a://ecommerce-data-lake-airflow/processed/category_analytics/"
        )

    # -----------------------------------------------------
    # LOG ÉXITO
    # -----------------------------------------------------

    logging.info(
        "ETL completado correctamente"
    )

# =========================================================
# MANEJO DE ERRORES
# =========================================================

except Exception as e:

    logging.exception(
        f"Error durante ETL: {str(e)}"
    )

    raise

# =========================================================
# CERRAR SPARK SESSION
# =========================================================

finally:

    logging.info(
        "Cerrando Spark Session..."
    )

    spark.stop()
