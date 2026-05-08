import os
import boto3
import json
import datetime
from botocore.client import Config
from utils import get_logger

logger = get_logger("extractor")

# Configuration for MinIO
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "password123")
BUCKET_NAME = "bronze"

def get_s3_client():
    return boto3.client(
        's3',
        endpoint_url=MINIO_ENDPOINT,
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
        config=Config(signature_version='s3v4'),
        region_name='us-east-1'
    )

def upload_to_bronze(data, filename):
    s3 = get_s3_client()
    try:
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=f"orders/{filename}",
            Body=json.dumps(data)
        )
        logger.info(f"Uploaded {filename} to {BUCKET_NAME}/orders/")
    except Exception as e:
        logger.error(f"Failed to upload {filename}: {str(e)}")
        raise

def simulate_extraction():
    logger.info("Starting extraction simulation...")
    # Mocking data extraction from an API
    mock_data = {
        "order_id": "abc-123",
        "customer_id": "cust-999",
        "order_status": "delivered",
        "items": [
            {"product_id": "prod-1", "price": 100.00},
            {"product_id": "prod-2", "price": 50.00}
        ],
        "extracted_at": datetime.datetime.now().isoformat()
    }
    
    filename = f"order_{mock_data['order_id']}.json"
    upload_to_bronze(mock_data, filename)
    logger.info("Extraction simulation completed successfully.")

if __name__ == "__main__":
    simulate_extraction()
