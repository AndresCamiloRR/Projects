import csv
import logging
from tempfile import NamedTemporaryFile
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.amazon.aws.hooks.s3 import S3Hook

default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

def postgres_to_s3(ds_nodash, data_interval_end):
    # next_ds_nodash no longer exists :c
    next_ds_nodash = data_interval_end.strftime("%Y%m%d")
    # Query data
    hook = PostgresHook(postgres_conn_id="postgres_localhost")
    conn = hook.get_conn()
    cursor = conn.cursor()
    cursor.execute("select * from orders where date >= %s and date < %s",(ds_nodash, next_ds_nodash))
    with NamedTemporaryFile(mode='w+', suffix=f"{ds_nodash}") as f:
        csv_writer = csv.writer(f)
        csv_writer.writerow([i[0] for i in cursor.description])  # write headers
        csv_writer.writerows(cursor) # write data
        f.flush()
        cursor.close()
        conn.close()
        logging.info(f"Data written to {f.name}")
    
        # Upload to S3
        s3_hook = S3Hook(aws_conn_id='minio_conn')
        s3_hook.load_file(
            filename = f.name,
            key = f'orders/{ds_nodash}.txt',
            bucket_name='airflow',
            replace=True
        )


with DAG(
    dag_id="postgres_hook_s3_dag",
    default_args=default_args,
    start_date=datetime(2025, 9, 1, 11),
    schedule='@daily'
) as dag:
    task1 = PythonOperator(
        task_id='postgres_to_s3',
        python_callable=postgres_to_s3
    )