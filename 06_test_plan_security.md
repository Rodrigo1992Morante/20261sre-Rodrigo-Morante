# Security Test Plan

## 1. Objective
Ensure that the ETL pipeline complies with data privacy regulations (LGPD) and that access to sensitive data is restricted and monitored.

## 2. Test Scenarios

### 2.1 PII Masking/Removal
- **Description**: Verify if sensitive customer data (Names, Emails, Documents) is properly handled in the `transform.py` script.
- **Goal**: Confirm that the Silver layer (Parquet) and Gold layer (PostgreSQL) contain no clear-text PII.
- **Verification**: SQL query on `dim_customers` to check for sensitive fields.

### 2.2 Access Control (RBAC)
- **Description**: Verify if different users have appropriate permissions in Airflow and PostgreSQL.
- **Goal**: `olist_user` should only have read/write access to the `olist_dw` database, while `airflow` user handles the pipeline.
- **Verification**: Attempting to connect to PostgreSQL with limited users and perform restricted actions.

### 2.3 Credential Management
- **Description**: Ensure no secrets are hardcoded in the source code.
- **Goal**: All credentials must be sourced from environment variables or a Secret Manager.
- **Verification**: Automated scan for secrets in `src/` and `docker-compose.yml`.

## 3. Compliance
- **LGPD Audit**: Document the data lifecycle and where anonymization occurs.
