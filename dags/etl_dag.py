from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.extract import fetch_nhs_like_data, fetch_gov_like_data
from src.transform import transform_nhs_data, transform_gov_data
from src.load import load_hospital_data, load_gov_data


def run_nhs_pipeline():
    file = fetch_nhs_like_data()
    df = transform_nhs_data(file)
    load_hospital_data(df)


def run_gov_pipeline():
    file = fetch_gov_like_data()
    df = transform_gov_data(file)
    load_gov_data(df)


default_args = {
    "start_date": datetime(2024, 1, 1),
    "catchup": False
}

with DAG(
    "uk_public_data_etl",
    default_args=default_args,
    schedule_interval="@daily",
    description="UK Public Data ETL Pipeline"
) as dag:

    nhs_task = PythonOperator(
        task_id="nhs_pipeline",
        python_callable=run_nhs_pipeline
    )

    gov_task = PythonOperator(
        task_id="gov_pipeline",
        python_callable=run_gov_pipeline
    )

    nhs_task >> gov_task