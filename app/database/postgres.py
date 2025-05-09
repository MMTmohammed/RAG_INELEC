import psycopg2

from app.configs.config import postgres_conn_config
from dotenv import load_dotenv


load_dotenv()


conn = psycopg2.connect(**postgres_conn_config)

cur = conn.cursor()

POSTGRES_DB_NAME = "postgres"