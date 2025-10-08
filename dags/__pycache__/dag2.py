from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.bash_operator import BashOperator 


with DAG (
    dag_id = "dag2",
    start_date = datetime(2025, 9, 29),
    schedule_interval = timedelta(minutes= 1),
    catchup = False
) as dag :

    task_welcome = BashOperator(
        task_id = "welcome",
        bash_command = 'echo "Welcome to Airflow"' 
    )

    task_hello = BashOperator(
        task_id = "hello",
        bash_command = 'echo "Hello, My name is Ahmed Youssef Iam DataEngineer Working in DEPI"'
    )

task_welcome >> task_hello

