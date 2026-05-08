# Requirements Traceability Matrix (RTM)

| ID | Requirement | Component / Implementation | Verification |
|:---|:---|:---|:---|
| **RF-01** | Process 100k orders/day | `src/extract.py` & `dags/olist_etl_dag.py` | Load Test Plan (`05_test_plan_load.md`) |
| **RF-02** | Load into Analytical DB | `src/load.py` (to PostgreSQL) | Manual Check in `olist_dw` |
| **RF-03** | Daily Dashboards | `init-db.sql` (Star Schema) | Query performance verification |
| **RNF-01**| Idempotency | `transform.py` (Deduplication) & `load.py` (UPSERT) | `tests/test_etl_logic.py` |
| **RNF-02**| Observability | `src/utils.py` & Airflow Logging | Airflow Log Inspection |
| **RNF-03**| Resilience | Airflow Retries & S3 Persistence | Simulated Failure Recovery |
| **RNF-04**| No Data Loss | S3 Bronze persistence | Record count auditing script |
| **RNF-05**| LGPD / PII Handling | `transform.py` (Column filtering/masking) | PII Audit |
