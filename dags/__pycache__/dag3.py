from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.python_operator import PythonOperator
def print_nums():
    for i in range(10):
        print(i)

with DAG (
    dag_id = "dag3",
    start_date = datetime(2025, 9, 29),
    schedule_interval = timedelta(minutes= 1),
    catchup = False
) as dag :
    task_python = PythonOperator(
        task_id = 'python_task',
        python_callable = print_nums
    )
