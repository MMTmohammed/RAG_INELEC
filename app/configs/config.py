from dotenv import load_dotenv
import os 

load_dotenv()

postgres_conn_config = {
  'dbname': os.getenv("PG_DB_NAME"),
  'user': os.getenv("PG_USER"),
  'password': os.getenv("PG_PASSWORD"),
  'host': os.getenv("PG_HOST"),
  'port': os.getenv("PG_PORT"),
}