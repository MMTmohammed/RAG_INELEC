import psycopg2
from sqlalchemy import create_engine

from app.configs.config import postgres_conn_config
from app.utils.utils import get_env_variable

# PG_CONNECTIONS = get_env_variable("PG_CONNECTIONS")
PG_CONNECTIONS="postgresql://myuser:mypassword@localhost:5432/postgres"

conn = psycopg2.connect(PG_CONNECTIONS)
vector_conn = create_engine(url=PG_CONNECTIONS)

cur = conn.cursor()