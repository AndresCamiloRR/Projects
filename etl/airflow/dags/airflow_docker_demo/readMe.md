# 🚀 Airflow Docker Demo

In this folder, you'll find my implementation of the [airflow tutorial for beginners](https://www.youtube.com/watch?v=K9AnJ9_ZAXE&list=PLwFJcsJ61oujAqYpMp1kdUBcPG0sE0QMT) since I'm currently learning about airflow and its core concepts.

## DAGs on the folder
* bash_dag.py
* catchup_dag.py
* minio_s3_dag.py
* postgres_dag.py
* python_operator_dag.py
* python_task_dag.py

## Notes
* In the compose the port 5432 is already exposed for the use of postgres_dag, you'll only need to create the Postgres connection in airflow.
* For the use of minio_s3_dag you'll need to docker run minio, create a bucket named airflow, upload data/data.csv and create the Amazon Web Services connection so it can be poked and test it

    ```
    docker run \
    -p 9000:9000 \
    -p 9001:9001 \
    --name minio \
    -e "MINIO_ROOT_USER=ROOTNAME" \
    -e "MINIO_ROOT_PASSWORD=CHANGEME123" \
    quay.io/minio/minio server /data --console-address ":9001"
    ```


* For the postgres_hook_dag you'll need to create a table, import the data and update a record inside the csv so it's date is between today and tomorrow

    ```SQL
    create table if not exists public.orders (
        order_id character varying,
        date date,
        product_name character varying,
        quantity integer,
        primary key (order_id)
    )
    ```

## Dictionary
(Based on my understanding and the [docs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html) ;D)

* **DAG**: it's a worflow/sequence of tasks as a Directed Acyclic Graph (DAG), it's instance is called DAG run

* **Task**: the basic unit of execution in Airflow, it's types/templates are Operators, Sensors, TaskFlow

* **Operator**: it basically works as an interface (the generic task) that the rest of operators implements to perfom an established task, for example
    * BashOperator - executes a bash command
    * PythonOperator - calls an arbitrary Python function
    * EmailOperator - sends an email

* **Sensors**: it's an operator focused on waiting for something to happen, it can be timed-based, waiting for a file or any external event:
    * poke (default): the sensor takes up a worker slot for it's entire time (constant polling)
    * reschedule: takes up a worker slot only when it is checking, and sleeps for a set duration between checks (scheduled polling)

* **TaskFlow**: basically use your own python code as tasks using the decorator @task so you can mix them with the templates that operator already offers