import os
import boto3
import pandas as pd
from sqlalchemy import create_engine, text
from botocore.client import Config
from io import BytesIO
from utils import get_logger

logger = get_logger("loader")

# Configuration for MinIO
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "password123")
SILVER_BUCKET = "silver"

# Configuration for PostgreSQL
DB_USER = os.getenv("POSTGRES_USER", "olist_user")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "olist_password")
DB_HOST = os.getenv("POSTGRES_HOST", "analytical-db")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "olist_dw")

def get_s3_client():
    return boto3.client(
        's3',
        endpoint_url=MINIO_ENDPOINT,
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
        config=Config(signature_version='s3v4'),
        region_name='us-east-1'
    )

def get_db_engine():
    conn_str = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(conn_str)

def load_silver_to_gold():
    logger.info("Starting load: Silver -> Gold (Analytical DB)")
    s3 = get_s3_client()
    engine = get_db_engine()
    
    try:
        # List objects in silver/orders/
        response = s3.list_objects_v2(Bucket=SILVER_BUCKET, Prefix="orders/")
        
        if 'Contents' not in response:
            logger.warning("No files found in silver layer.")
            return

        for obj in response['Contents']:
            file_key = obj['Key']
            if not file_key.endswith('.parquet'):
                continue
                
            logger.info(f"Loading file {file_key}")
            file_obj = s3.get_object(Bucket=SILVER_BUCKET, Key=file_key)
            df = pd.read_parquet(BytesIO(file_obj['Body'].read()))
            
            orders_to_load = df[['order_id', 'customer_id', 'order_status']]
            
            with engine.begin() as connection:
                for _, row in orders_to_load.iterrows():
                    connection.execute(
                        text("INSERT INTO fact_orders (order_id, customer_id, order_status) "
                             "VALUES (:order_id, :customer_id, :order_status) "
                             "ON CONFLICT (order_id) DO UPDATE SET order_status = EXCLUDED.order_status"),
                        {"order_id": row['order_id'], "customer_id": row['customer_id'], "order_status": row['order_status']}
                    )
            
            logger.info(f"Loaded {len(orders_to_load)} records from {file_key} to fact_orders.")
        
        logger.info("Load process completed successfully.")
    except Exception as e:
        logger.error(f"Load failed: {str(e)}")
        raise

if __name__ == "__main__":
    load_silver_to_gold()
