from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id="catchup_backfill_dag",
    default_args=default_args,
    start_date=datetime(2025, 9, 1, 11),
    schedule='@daily',
    catchup=True,
) as dag:
    task1 = BashOperator(
        task_id="first_task",
        bash_command="echo 'I am the first task running!'"
    )
