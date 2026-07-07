from datetime import datetime
import  requests

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

def print_message():
    print("RCA ingestion DAG triggered successfully")


def process_batch_records():
    print("Calling Intelligent RCA ingestion API")

    response = requests.post(
        "http://host.docker.internal:8000/rca/suggestion",
        json={
            "batch_size": 20
        },
        timeout=300
    )
    print("Status Code:", response.status_code)
    print("Response:", response.text)


with DAG(
        dag_id="rca_ingestion_dag",
        description="Incremental RCA ingestion pipeline",
        start_date=datetime(2026, 7, 6),
        schedule="@hourly",
        catchup=False,
        tags={"genai", "rca"},
) as dag:

    start_task = PythonOperator(
        task_id="print_message",
        python_callable=print_message,
    )

    ingestion_task = PythonOperator(
        task_id="process_batch_records",
        python_callable=process_batch_records,
    )

    start_task >> ingestion_task
