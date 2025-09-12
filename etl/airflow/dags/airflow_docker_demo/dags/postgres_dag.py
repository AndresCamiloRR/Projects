from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id="postgres_dag",
    default_args=default_args,
    start_date=datetime(2025, 9, 1, 11),
    schedule='@daily'
) as dag:
    
    task1 = SQLExecuteQueryOperator(
        task_id="create_table",
        conn_id="postgres_localhost",
        sql="""
        CREATE TABLE IF NOT EXISTS dag_runs (
            dt date,
            dag_id varchar(255),
            primary key (dt, dag_id)
        );
        """
    )

    task2 = SQLExecuteQueryOperator(
        task_id="insert_dag_run",
        conn_id="postgres_localhost",
        sql="""
        INSERT INTO dag_runs (dt, dag_id) VALUES ('{{ ds }}', '{{ dag.dag_id }}');
        """
    )

    task3 = SQLExecuteQueryOperator(
        task_id="drop_table",
        conn_id="postgres_localhost",
        sql="""
        DROP TABLE IF EXISTS dag_runs;
        """
    )

    task3 >> task1 >> task2