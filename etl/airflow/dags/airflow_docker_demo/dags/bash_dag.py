from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id="first_dag",
    default_args=default_args,
    description="First DAG",
    start_date=datetime(2025, 9, 7, 11),
    schedule='@daily',
) as dag:
    task1 = BashOperator(
        task_id="first_task",
        bash_command="echo 'Hello world! this is my first task'",
    )

    task2 = BashOperator(
        task_id="second_task",
        bash_command="echo 'I am the second task running after the first one!'",
    )

    task3 = BashOperator(
        task_id="third_task",
        bash_command="echo 'I am the third task running after first one and at the same time as the second one!'",
    )

    # Dependency method 1
    # task1.set_downstream(task2)
    # task1.set_downstream(task3)

    # Dependency method 2
    # task1 >> task2
    # task1 >> task3

    # Dependency method 3
    task1 >> [task2, task3]