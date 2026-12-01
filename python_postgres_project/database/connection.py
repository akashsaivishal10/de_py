import psycopg
from config.config import DB_CONFIG


def get_connection():
    try:
        conn = psycopg.connect(**DB_CONFIG)
        print("PostgreSQL connection successful!")
        return conn
    except psycopg.Error as e:
        print(f"Database connection failed: {e}")
    raise
