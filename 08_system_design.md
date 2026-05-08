# System Design - Olist ETL

## 1. Overview
This system implements a robust ETL pipeline for processing Olist marketplace orders, designed to handle 100,000 orders daily. It follows a multi-layered data lake architecture (Medallion Architecture) and a star schema for the analytical serving layer.

## 2. Component Architecture

### 2.1 Storage Layer (Data Lake)
- **Technology**: MinIO (S3 Compatible)
- **Bronze**: Stores raw JSON files directly from the source API.
- **Silver**: Stores cleaned and deduplicated Parquet files.
- **Gold**: Represented by the Star Schema in the analytical database.

### 2.2 Processing & Orchestration
- **Orchestrator**: Apache Airflow. Manages the DAG `olist_etl_pipeline`.
- **Scripts**:
    - `extract.py`: Handles API ingestion.
    - `transform.py`: Performs cleaning, deduplication (Idempotency), and PII masking.
    - `load.py`: Executes incremental UPSERTs into the analytical DB.

### 2.3 Analytical Database
- **Technology**: PostgreSQL 15.
- **Schema**: Star Schema with `fact_orders` and `fact_order_items` as central tables, supported by dimensions like `dim_products` and `dim_customers`.

## 3. Reliability & Integrity Design

### 3.1 Idempotency
- **Transformation Stage**: Uses `drop_duplicates` on `order_id` to ensure that even if raw files are re-processed, only one record per order remains.
- **Load Stage**: Uses PostgreSQL `ON CONFLICT (order_id) DO UPDATE` to ensure that re-running the load doesn't duplicate data but instead updates existing records.

### 3.2 Observability
- **Logging**: Centralized via `src/utils.py`. All scripts output structured logs to stdout, captured by Airflow.
- **Monitoring**: Airflow UI provides real-time status of pipeline runs and task failures.

### 3.3 Data Integrity
- **Deduplication**: Verified via automated tests in `tests/test_etl_logic.py`.
- **Atomicity**: Database loads are wrapped in transactions (`engine.begin()`).
