# Data Engineering Pipeline with Airflow, Spark and AWS S3

## Descripción

Pipeline de datos end-to-end orientado a Data Engineering que automatiza la extracción, transformación y almacenamiento de datos utilizando Apache Airflow, Apache Spark y Amazon S3.

El proyecto consume datos desde una API pública de e-commerce, almacena la información en una zona RAW de un Data Lake en S3, ejecuta transformaciones analíticas con Spark y genera datasets procesados en formato Parquet para análisis posteriores.

---

## Arquitectura

API FakeStore
↓
Airflow DAG
↓
Extract Task (Python)
↓
S3 Raw Layer
↓
Spark ETL
↓
S3 Processed Layer (Parquet)
↓
Athena / Analytics

---

## Tecnologías

* Apache Airflow 2.10.5
* Apache Spark 3.5.1
* Hadoop 3
* Python 3.12
* PostgreSQL 15
* Docker & Docker Compose
* Amazon S3
* Boto3
* PySpark

---

## Flujo ETL

### Task 1 — Extract

Obtiene información de productos desde la API pública:

https://fakestoreapi.com/products

Funciones:

* Consumo de API REST
* Manejo de errores HTTP
* Logging
* Persistencia temporal en JSON

Resultado:

/tmp/products_YYYYMMDD_HHMMSS.json

---

### Task 2 — Upload Raw Data

Carga los archivos JSON generados hacia Amazon S3.

Destino:

s3://ecommerce-data-lake-airflow/raw/products/

Funciones:

* Integración con AWS S3 mediante boto3
* Manejo de excepciones
* Logging detallado
* Organización tipo Data Lake

---

### Task 3 — Spark Analytics

Lee archivos JSON desde la capa RAW.

Transformaciones:

* Agrupación por categoría
* Conteo de productos
* Precio promedio por categoría

Tecnologías:

* PySpark
* DataFrames API
* Aggregations

Resultado:

category
total_products
avg_price

---

### Task 4 — Save Processed Data

Almacena los resultados procesados en formato Parquet.

Destino:

s3://ecommerce-data-lake-airflow/processed/category_analytics/

Beneficios:

* Formato columnar
* Menor almacenamiento
* Consultas más rápidas
* Compatible con Athena

---

## Estructura del Proyecto

ecommerce-airflow-pipeline/

├── dags/
│   └── ecommerce_pipeline.py
│
├── scripts/
│   ├── extract_api.py
│   └── upload_s3.py
│
├── spark_jobs/
│   └── process_orders.py
│
├── logs/
│
├── Dockerfile
│
├── docker-compose.yml
│
├── .env
│
└── README.md

---

## Configuración

### Crear carpeta de logs

mkdir -p logs

### Asignar permisos

sudo chown -R 50000:0 logs

sudo chmod -R 775 logs

---

## Variables de entorno

Archivo .env

POSTGRES_USER=airflow
POSTGRES_PASSWORD=airflow
POSTGRES_DB=airflow

AIRFLOW_SECRET_KEY=your_secret_key

AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=us-east-1

---

## Levantar el proyecto

Construir imágenes:

docker compose build

Iniciar servicios:

docker compose up -d

Verificar contenedores:

docker ps

Acceder a Airflow:

http://localhost:8080

---

## Componentes Docker

* PostgreSQL
* Airflow Webserver
* Airflow Scheduler
* Spark 3.5.1
* Hadoop 3

---

## Habilidades Clave

* Diseño de pipelines ETL
* Orquestación con Airflow
* Procesamiento distribuido con Spark
* Integración con AWS S3
* Arquitectura Data Lake
* Dockerización de servicios
* Logging y manejo de errores
* Automatización de workflows

---

## Resultados

-. Pipeline completamente automatizado

-. Procesamiento distribuido con Spark

-. Integración con AWS S3

-. Almacenamiento en formato Parquet

-. Orquestación mediante Airflow

-. Arquitectura reproducible mediante Docker
