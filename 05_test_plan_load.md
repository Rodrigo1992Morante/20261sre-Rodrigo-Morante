# Load Test Plan

## 1. Objective
Verify if the system can handle the ingestion, transformation, and load of 100,000 orders within a 24-hour window, maintaining stability and data integrity.

## 2. Test Scenarios

### 2.1 Burst Ingestion
- **Description**: Ingest 100k records in a single batch into the Bronze layer.
- **Goal**: Measure the time taken to upload 100k JSON files to MinIO.
- **Success Criteria**: Time < 2 hours.

### 2.2 End-to-End Throughput
- **Description**: Run the full `olist_etl_pipeline` with 100k records.
- **Goal**: Measure total time from Bronze to Gold.
- **Success Criteria**: Time < 6 hours.

### 2.3 Concurrent Reads
- **Description**: Query the analytical database while the load process is active.
- **Goal**: Ensure dashboard performance is not degraded by the ETL process.

## 3. Tools
- **Locust/JMeter**: For simulating API ingestion.
- **Python Scripts**: For generating 100k mock records.
- **CloudWatch/Grafana**: For monitoring CPU/Memory usage.
