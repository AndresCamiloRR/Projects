from datetime import datetime, timedelta
from airflow.decorators import dag, task

default_args = {
    'owner': 'andresk',
    'retries': 5,
    'retry_delay': timedelta(minutes=2),
}

@dag(dag_id="python_task_dag",
     default_args=default_args,
     schedule='@daily',
     start_date=datetime(2025, 9, 7, 11))
def hello_world_etl():

    @task(multiple_outputs=True)
    def get_name():
        first_name = 'Andres'
        last_name = 'Romero'
        return {
            'first_name': first_name,
            'last_name': last_name
        }
    
    @task
    def get_age():
        age = 21
        return age
    
    @task
    def greet(first_name: str, last_name: str, age: int):
        print(f"Hello world! My name is {first_name} {last_name} and I am {age} years old.")

    name_dict = get_name()
    age = get_age()
    
    greet(name_dict['first_name'], name_dict['last_name'], age)

greet_dag = hello_world_etl()