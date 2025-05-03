from dotenv import load_dotenv
import os 

load_dotenv()

postgres_conn_config = {
  'database': os.getenv("POSTGRES_DB_NAME"),
  'user': os.getenv("POSTGRES_USER"),
  'password': os.getenv("POSTGRES_PASSWORD"),
  'host': os.getenv("POSTGRES_HOST"),
  'port': os.getenv("POSTGRES_PORT"),
}