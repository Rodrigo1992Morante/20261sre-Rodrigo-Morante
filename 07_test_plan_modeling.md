# Modeling Test Plan

## 1. Objective
Validate the integrity and correctness of the Star Schema implementation in the analytical database.

## 2. Test Scenarios

### 2.1 Schema Validation
- **Description**: Verify if all tables defined in `init-db.sql` were created correctly.
- **Goal**: Confirm presence of primary keys, foreign keys, and indexes.
- **Verification**: Query `information_schema.tables` and `information_schema.key_column_usage`.

### 2.2 Relationship Integrity
- **Description**: Verify if records in `fact_orders` correctly reference existing records in `dim_customers`.
- **Goal**: No orphaned records in the fact table.
- **Verification**: SQL Join query counting nulls in foreign key columns.

### 2.3 Data Consistency (Bronze vs Gold)
- **Description**: Compare the record count in the raw Bronze files with the final count in the Gold layer.
- **Goal**: `Count(Bronze) - Duplicates == Count(Gold)`.
- **Verification**: Data audit script that reads S3 and queries PostgreSQL.

### 2.4 Query Performance
- **Description**: Measure the time to run common dashboard queries (e.g., "Total sales per state").
- **Goal**: Query execution time < 1 second for 100k records.
- **Verification**: Execution plan analysis (`EXPLAIN ANALYZE`).
