from dotenv import load_dotenv
import os 

load_dotenv()

postgres_conn_config = {
  'dbname': os.getenv("POSTGRES_DB_NAME"),
  'user': os.getenv("POSTGRES_USER"),
  'password': os.getenv("POSTGRES_PASSWORD"),
  'host': os.getenv("POSTGRES_HOST"),
  'port': os.getenv("POSTGRES_PORT"),
}

# from pydantic_settings import BaseSettings, SettingsConfigDict


# class PgConnSettings(BaseSettings):
#   PG_DB_NAME: str
#   PG_USER: str
#   PG_PASSWORD: str
#   PG_HOST: str
#   PG_PORT: str

#   model_config = SettingsConfigDict(".env") 