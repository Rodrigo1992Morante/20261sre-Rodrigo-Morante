# README - Olist ETL System

## 🚀 Overview
This repository contains the architecture and implementation of an ETL system for Olist marketplace orders.

## 🛠️ Architecture
- **Data Lake**: MinIO (Bronze/Silver/Gold)
- **Analytical DB**: PostgreSQL (Star Schema)
- **Orchestration**: Apache Airflow
- **Processing**: Python (Pandas/SQLAlchemy)

## 📦 How to Run

1.  **Prerequisites**: Docker & Docker Compose.
2.  **Start Services**:
    ```bash
    docker compose up -d
    ```
3.  **Access UIs**:
    - **Airflow**: [http://localhost:8080](http://localhost:8080) (admin/admin)
    - **MinIO Console**: [http://localhost:9001](http://localhost:9001) (admin/password123)

## 🧪 Testing
Run the idempotency and logic tests:
```bash
pip install pandas pyarrow boto3 sqlalchemy psycopg2-binary
python3 tests/test_etl_logic.py
```

## 📂 Project Structure
- `src/`: ETL scripts.
- `dags/`: Airflow DAG definitions.
- `specs/`: Project requirements.
- `init-db.sql`: Analytical database schema.
- `docker-compose.yml`: Local infrastructure setup.
