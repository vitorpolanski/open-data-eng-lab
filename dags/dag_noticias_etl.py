from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from pipelines.extract_noticias.bronze_extract_noticias_estado import run_bronze_etl
from pipelines.extract_noticias.silver_transform_noticias_estado import run_silver_etl
from pipelines.extract_noticias.gold_load_noticias_estado import run_gold_etl
from utils.generic_send_email import sucesso_callback, falha_callback
from functools import partial

projeto = 'Extrator de Noticias GovPB'

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 7, 29),
    'retries': 1,
    'on_success_callback': partial(sucesso_callback, projeto),
    'on_failure_callback': partial(falha_callback, projeto),
}

with DAG(
    dag_id='dag_noticias_etl',
    default_args=default_args,
    description='Extração de notícias de portais oficiais do estado da Paraíba',
    schedule_interval='@daily',  # ou defina um cron personalizado
    catchup=False
) as dag:

    bronze_task = PythonOperator(
        task_id='bronze_etl',
        python_callable=run_bronze_etl,
        op_kwargs ={
            'data_extracao': '{{ ds }}',
            'site': 'https://paraiba.pb.gov.br/noticias'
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
