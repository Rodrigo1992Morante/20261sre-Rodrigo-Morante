import os
import boto3
import json
import pandas as pd
from botocore.client import Config
from io import BytesIO
from utils import get_logger

logger = get_logger("transformer")

# Configuration for MinIO
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "password123")
BRONZE_BUCKET = "bronze"
SILVER_BUCKET = "silver"

def get_s3_client():
    return boto3.client(
        's3',
        endpoint_url=MINIO_ENDPOINT,
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
        config=Config(signature_version='s3v4'),
        region_name='us-east-1'
    )

def transform_bronze_to_silver():
    logger.info("Starting transformation: Bronze -> Silver")
    s3 = get_s3_client()
    
    try:
        # List objects in bronze/orders/
        response = s3.list_objects_v2(Bucket=BRONZE_BUCKET, Prefix="orders/")
        
        if 'Contents' not in response:
            logger.warning("No files found in bronze layer.")
            return

        all_orders = []
        for obj in response['Contents']:
            file_key = obj['Key']
            if not file_key.endswith('.json'):
                continue
                
            file_obj = s3.get_object(Bucket=BRONZE_BUCKET, Key=file_key)
            data = json.loads(file_obj['Body'].read().decode('utf-8'))
            all_orders.append(data)

        if not all_orders:
            logger.info("No orders to process.")
            return

        logger.info(f"Processing {len(all_orders)} files from Bronze.")
        df = pd.DataFrame(all_orders)

        # 1. Deduplication (RNF-01) - Ensuring idempotency
        df_clean = df.drop_duplicates(subset=['order_id'], keep='last')
        logger.info(f"Deduplication complete. {len(df_clean)} unique orders remaining.")

        # 2. Basic Cleaning
        df_clean['order_status'] = df_clean['order_status'].str.lower()
        
        # 3. LGPD / PII Handling
        required_cols = ['order_id', 'customer_id', 'order_status']
        df_clean = df_clean[required_cols]

        # Save to Silver Layer as Parquet
        out_buffer = BytesIO()
        df_clean.to_parquet(out_buffer, index=False)
        
        timestamp = pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')
        silver_key = f"orders/processed_orders_{timestamp}.parquet"
        
        s3.put_object(
            Bucket=SILVER_BUCKET,
            Key=silver_key,
            Body=out_buffer.getvalue()
        )
        
        logger.info(f"Transformation complete. Saved to {SILVER_BUCKET}/{silver_key}")
    except Exception as e:
        logger.error(f"Transformation failed: {str(e)}")
        raise

if __name__ == "__main__":
    transform_bronze_to_silver()
