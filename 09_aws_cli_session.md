# AWS CLI Session - MinIO (Simulated S3) Verification

Use these commands to interact with the local Data Lake.

## 1. Configure AWS CLI for Local MinIO
```bash
aws configure set aws_access_key_id admin
aws configure set aws_secret_access_key password123
aws configure set region us-east-1
```

## 2. List Buckets
```bash
aws --endpoint-url http://localhost:9000 s3 ls
```

## 3. List Bronze Layer (Raw Data)
```bash
aws --endpoint-url http://localhost:9000 s3 ls s3://bronze/orders/ --recursive
```

## 4. List Silver Layer (Processed Data)
```bash
aws --endpoint-url http://localhost:9000 s3 ls s3://silver/orders/ --recursive
```

## 5. Download a file for inspection
```bash
aws --endpoint-url http://localhost:9000 s3 cp s3://bronze/orders/order_abc-123.json .
```
