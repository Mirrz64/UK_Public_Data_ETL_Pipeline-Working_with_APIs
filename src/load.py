import psycopg2
from psycopg2.extras import execute_batch
import pandas as pd
from src.config_loader import CONFIG

def get_connection():
    db_config = CONFIG["database"]
    return psycopg2.connect(
        host=db_config["host"],
        database=db_config["database"],
        user=db_config["user"],
        password=db_config["password"],
        port=db_config["port"]
    )

def load_hospital_data(file_path):
    df = pd.read_csv(file_path)
    conn = get_connection()
    cur = conn.cursor()

    # 1. Automatically create the table if it doesn't exist yet
    create_table_query = """
        CREATE TABLE IF NOT EXISTS hospital_wait_times (
            id SERIAL PRIMARY KEY,
            hospital_name VARCHAR(255),
            region VARCHAR(100),
            department VARCHAR(100),
            waiting_time INTEGER,
            record_date DATE
        );
    """
    cur.execute(create_table_query)

    # 2. Insert your batch data
    query = """
        INSERT INTO hospital_wait_times (
            hospital_name, region, department, waiting_time, record_date
        ) VALUES (%s, %s, %s, %s, %s)
    """
    
    # Convert dataframe rows to tuples list
    data_tuples = [tuple(x) for x in df.to_numpy()]
    
    execute_batch(cur, query, data_tuples)
    conn.commit()
    cur.close()
    conn.close()

def load_gov_data(file_path):
    df = pd.read_csv(file_path)
    conn = get_connection()
    cur = conn.cursor()

    # 1. Automatically create the table if it doesn't exist yet
    create_table_query = """
        CREATE TABLE IF NOT EXISTS gov_stats (
            id SERIAL PRIMARY KEY,
            dataset_name VARCHAR(255),
            region VARCHAR(100),
            metric_name VARCHAR(100),
            metric_value NUMERIC,
            record_date DATE
        );
    """
    cur.execute(create_table_query)

    # 2. Insert your batch data
    query = """
        INSERT INTO gov_stats (
            dataset_name, region, metric_name, metric_value, record_date
        ) VALUES (%s, %s, %s, %s, %s)
    """
    
    data_tuples = [tuple(x) for x in df.to_numpy()]
    
    execute_batch(cur, query, data_tuples)
    conn.commit()
    cur.close()
    conn.close()