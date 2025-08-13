from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from pipelines.bronze_extract_noticias_estado import run_bronze_etl
from pipelines.silver_transform_noticias_estado import run_silver_etl
from pipelines.gold_load_noticias_estado import run_gold_etl

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 7, 29),
    'retries': 1,
}

with DAG(
    dag_id='dag_noticias_etl',
    default_args=default_args,
    description='ETL de notícias com camadas Bronze, Silver e Gold',
    schedule_interval='@daily',  # ou defina um cron personalizado
    catchup=False
) as dag:

    bronze_task = PythonOperator(
        task_id='bronze_etl',
        python_callable=run_bronze_etl,
        op_kwargs ={
            'data_extracao': '{{ ds }}',
            'site': 'nome_do_site_aqui'
        }
    )

    silver_task = PythonOperator(
        task_id='silver_etl',
        python_callable=run_silver_etl,
        op_kwargs={
            'data_extracao': '{{ ds }}'
        }
    )

    gold_task = PythonOperator(
        task_id='gold_etl',
        python_callable=run_gold_etl
    )

    # Define a ordem de execução das tarefas
    bronze_task >> silver_task >> gold_task
