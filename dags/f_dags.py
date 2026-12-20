from datetime import datetime

from airflow import DAG

from airflow.operators.bash import BashOperator

with DAG(dag_id = 'd', start_date = datetime(2026, 12, 18)) as dag:

    prepare = BashOperator(task_id = 'prepare', bash_command = 'python pipeline/prepare.py')

    evaluate = BashOperator(task_id = 'evaluate', bash_command = 'python pipeline/evaluate.py')

    validate = BashOperator(task_id = 'validate', bash_command = 'python pipeline/validate.py')

    publish = BashOperator(task_id = 'publish', bash_command = 'python pipeline/publish.py')

    prepare >> evaluate >> validate >> publish
