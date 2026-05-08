from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Add src to path to import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from extract import simulate_extraction
from transform import transform_bronze_to_silver
from load import load_silver_to_gold

default_args = {
    'owner': 'olist_admin',
    'depends_on_past': False,
    'start_date': datetime(2026, 5, 7),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'olist_etl_pipeline',
    default_args=default_args,
    description='Full ETL Pipeline: Extraction, Transformation and Load',
    schedule_interval=timedelta(days=1),
    catchup=False
) as dag:

    extract_task = PythonOperator(
        task_id='extract_from_api',
        python_callable=simulate_extraction,
    )

    transform_task = PythonOperator(
        task_id='transform_bronze_to_silver',
        python_callable=transform_bronze_to_silver,
    )

    load_task = PythonOperator(
        task_id='load_silver_to_gold',
        python_callable=load_silver_to_gold,
    )

    extract_task >> transform_task >> load_task
