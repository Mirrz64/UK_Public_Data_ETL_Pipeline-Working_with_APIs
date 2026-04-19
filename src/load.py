import psycopg2
from src.config import POSTGRES_CONFIG

def get_connection():
    return psycopg2.connect(**POSTGRES_CONFIG)


def load_hospital_data(df):
    conn = get_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO hospital_wait_times (
                hospital_name, region, department, waiting_time, record_date
            ) VALUES (%s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()


def load_gov_data(df):
    conn = get_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO gov_stats (
                dataset_name, region, metric_name, metric_value, record_date
            ) VALUES (%s, %s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()