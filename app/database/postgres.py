import psycopg2
from sqlalchemy import create_engine

from app.configs.config import postgres_conn_config

myconn = 'postgresql://myuser:mypassword@localhost:5432/postgres'
conn = psycopg2.connect(myconn)
v_conn = create_engine(myconn)

cur = conn.cursor()