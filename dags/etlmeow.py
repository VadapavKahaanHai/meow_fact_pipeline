from airflow import DAG
from airflow.providers.http.hooks.http import HttpHook
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import task
from datetime import datetime, timedelta
import requests
import json


POSTGRES_CONN_ID = 'postgres_default'
API_CONN_ID = 'meow_fact'

default_args = {
    'owner': 'airflow',
    'start_date' : datetime.now()
}

## DAG

with DAG(dag_id = 'meow' ,
         default_args = default_args,
         schedule = timedelta(seconds=30),
         catchup = False) as dags:
    
    
    @task()
    def extract_meow_fact():
        ## Extracting Random meow Fact
        
        # Use HTTP Hook to get meow data
        http_hook = HttpHook(http_conn_id=API_CONN_ID, method='GET')
        
        ## API Endpoint - empty since base URL is in connection
        endpoint = ''
        
        # Make the request
        response = http_hook.run(endpoint)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to fetch Meow Fact: {response.status_code}")
        
    @task()
    
    def transform_meow_data(meow_data):
        meow_fact = meow_data['data']
        transform_meow_fact = {
            'Fact': meow_fact
        }
    
        return transform_meow_fact
    
    @task()
    def load_meow_data(transform_meow_fact):
        
        pg_hook = PostgresHook(postgres_conn_id=POSTGRES_CONN_ID)
        conn = pg_hook.get_conn()
        cursor = conn.cursor()

        # Create table if it doesn't exist
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS meow_fact (
            Fact_ID SERIAL PRIMARY KEY,
            Fact TEXT NOT NULL
        );
        """)
        
        cursor.execute("""
        INSERT INTO meow_fact (Fact) 
        VALUES (%s);
        """, (transform_meow_fact['Fact'],))

        conn.commit()
        cursor.close()
        
    ## DAG Workflow - ETL Pipeline
    
    meow_data = extract_meow_fact()
    transform_meow_fact = transform_meow_data(meow_data)
    load_meow_data(transform_meow_fact)
     

    
    