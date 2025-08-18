from airflow.utils.email import send_email


def sucesso_callback(projeto,context):
    """
    Callback executado quando a DAG for concluída com sucesso.
    """
    dag_id = context.get("dag").dag_id
    subject = f"[Airflow] {projeto} - DAG concluída com sucesso"
    body = f"""
    Olá,<br><br>
    A DAG <b>{dag_id}</b> foi concluída com sucesso.<br><br>
    """
    send_email(to="seu.email@dominio.com", subject=subject, html_content=body)

def falha_callback(projeto,context):
    """
    Callback executado quando a DAG falhar.
    """
    dag_id = context.get("dag").dag_id
    task_id = context.get("task_instance").task_id
    log_url = context.get("task_instance").log_url

    subject = f"[Airflow] {projeto} - A DAG falhou"
    body = f"""
    Olá,<br><br>
    A DAG <b>{dag_id}</b> falhou na tarefa <b>{task_id}</b>.<br>
    Verifique os <a href="{log_url}">logs</a> para mais detalhes.<br><br>
    """
    send_email(to="seu.email@dominio.com", subject=subject, html_content=body)
