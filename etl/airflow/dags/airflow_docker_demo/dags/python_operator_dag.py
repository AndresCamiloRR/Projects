from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

#XCOM max size of 40K

default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

def greet(ti):
    first_name = ti.xcom_pull(key='first_name', task_ids='get_name')
    last_name = ti.xcom_pull(key='last_name', task_ids='get_name')
    age = ti.xcom_pull(key='age', task_ids='get_age')
    print(f"Hello world! My name is {first_name} {last_name} and I am {age} years old.")

def get_name(ti):
    ti.xcom_push(key='first_name', value='Andres')
    ti.xcom_push(key='last_name', value='Romero')

def get_age(ti):
    ti.xcom_push(key='age', value=21)

with DAG(
    dag_id="python_dag",
    default_args=default_args,
    description="First PythonOperator DAG",
    start_date=datetime(2025, 9, 7, 11),
    schedule='@daily',
) as dag:

    task1 = PythonOperator(
        task_id="first_task",
        python_callable=greet,
        op_kwargs={'age': 21}
    )

    task2 = PythonOperator(
        task_id="get_name",
        python_callable=get_name,
    )

    task3 = PythonOperator(
        task_id="get_age",
        python_callable=get_age,
    )

    task2 >> task1

    task3 >> task1
    