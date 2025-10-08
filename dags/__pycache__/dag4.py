from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta

def create_table():
    import psycopg2
    conn = psycopg2.connect(
        host='postgres',
        port=5432,
        user='airflow',
        password='airflow',
        dbname='postgres'
    )
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name TEXT,
            grade INTEGER
        );
    """)
    conn.commit()
    print("✅ Table 'students' created.")
    conn.close()

def insert_data():
    import psycopg2
    conn = psycopg2.connect(
        host='postgres',
        port=5432,
        user='airflow',
        password='airflow',
        dbname='postgres'
    )
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO students (name, grade)
        VALUES ('Ahmed', 95), ('Sara', 88), ('Youssef', 76);
    """)
    conn.commit()
    print("✅ Data inserted into 'students'.")
    conn.close()

def show_data():
    import psycopg2
    conn = psycopg2.connect(
        host='postgres',
        port=5432,
        user='airflow',
        password='airflow',
        dbname='postgres'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students;")
    rows = cursor.fetchall()
    print("📊 Students table content:")
    for row in rows:
        print(row)
    conn.close()

default_args = {
    'owner': 'ahmed',
    'start_date': datetime(2025, 10, 4),
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='dag_postgres_pipeline',
    default_args=default_args,
    schedule_interval=None,
    catchup=False
) as dag:
    t1 = PythonOperator(
        task_id='create_students_table',
        python_callable=create_table
    )

    t2 = PythonOperator(
        task_id='insert_students_data',
        python_callable=insert_data
    )

    t3 = PythonOperator(
        task_id='show_students_data',
        python_callable=show_data
    )

    t1 >> t2 >> t3
