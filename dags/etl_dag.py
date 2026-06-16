from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator  # 👈 Added BashOperator for dbt
from datetime import datetime, timedelta
import sys
import os

# Allow Airflow to cleanly find the 'src' package directly in the runtime root
sys.path.append("/opt/airflow")

from src.extract import fetch_nhs_like_data, fetch_gov_like_data
from src.transform import transform_nhs_data, transform_gov_data
from src.load import load_hospital_data, load_gov_data

default_args = {
    "owner": "Miracle Osabuogbe",
    "start_date": datetime(2026, 1, 1),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    "uk_public_data_etl",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False,
    description="Atomic UK Public Data ETL Pipeline"
) as dag:

    # --- NHS Sub-pipeline ---
    extract_nhs = PythonOperator(
        task_id="extract_nhs",
        python_callable=fetch_nhs_like_data
    )

    transform_nhs = PythonOperator(
        task_id="transform_nhs",
        python_callable=transform_nhs_data,
        op_kwargs={"file_path": "{{ task_instance.xcom_pull(task_ids='extract_nhs') }}"}
    )

    load_nhs = PythonOperator(
        task_id="load_nhs",
        python_callable=load_hospital_data,
        op_kwargs={"file_path": "{{ task_instance.xcom_pull(task_ids='transform_nhs') }}"}
    )

    # --- GOV Sub-pipeline ---
    extract_gov = PythonOperator(
        task_id="extract_gov",
        python_callable=fetch_gov_like_data
    )

    transform_gov = PythonOperator(
        task_id="transform_gov",
        python_callable=transform_gov_data,
        op_kwargs={"file_path": "{{ task_instance.xcom_pull(task_ids='extract_gov') }}"}
    )

    # --- Bronze Loading Tier ---
    load_gov = PythonOperator(
        task_id="load_gov",
        python_callable=load_gov_data,
        op_kwargs={"file_path": "{{ task_instance.xcom_pull(task_ids='transform_gov') }}"}
    )

    # --- Silver & Gold dbt Transformation Tier ---
    run_dbt_transformations = BashOperator(
        task_id="run_dbt_transformations",
        bash_command="dbt build --profiles-dir .",
        cwd="/opt/airflow/uk_public_data_transform",
        env={**os.environ}
    )

    # --- Execution Topology ---
    # Independent sub-pipelines process data sequentially
    extract_nhs >> transform_nhs >> load_nhs
    extract_gov >> transform_gov >> load_gov

    # Both pipelines must successfully load data into Postgres before dbt runs
    [load_nhs, load_gov] >> run_dbt_transformations