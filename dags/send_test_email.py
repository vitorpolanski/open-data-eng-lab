from airflow import DAG
from airflow.operators.email import EmailOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='send_daily_test_email',
    default_args=default_args,
    description='DAG que envia um email de teste diariamente',
    schedule='0 9 * * *',  # todos os dias às 9h
    start_date=datetime(2025, 7, 1),
    catchup=False,
    tags=['email', 'teste'],
) as dag:

    send_email = EmailOperator(
        task_id='send_test_email',
        to='vitorpolanski17@gmail.com',
        from_email='vitorpolanski17@gmail.com',
        subject='[Airflow] Email de Teste Diário',
        html_content="""
        <h3>Olá!</h3>
        <p>Esse é um email de teste enviado automaticamente pelo Apache Airflow.</p>
        <p><b>Data:</b> {{ ds }}</p>
        """,
    )

    send_email
