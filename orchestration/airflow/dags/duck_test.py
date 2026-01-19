from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="dbt_build",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["dbt", "duckdb"],
) as dag:
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command="""
        cd /opt/transformations/dbt && \
        dbt --version && \
        dbt build
        """,
    )