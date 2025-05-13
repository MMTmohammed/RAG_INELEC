from fastapi import FastAPI
from mangum import Mangum
from contextlib import asynccontextmanager
from utils.utils import get_env_variable

from app.models.model import create_tabel_chat_history, add_vector_extension
from app.utils.logger import logging
from app.routes.documents import file_route
from app.routes.rag import rag_route


# app = FastAPI()
PG_TABLE_NAME = get_env_variable("PG_TABLE_NAME")
APP_VERSION = get_env_variable("APP_VERSION")

@asynccontextmanager
def lifespan(app: FastAPI):
  create_tabel_chat_history(table_name=PG_TABLE_NAME)
  logging.info("Creating chat history table successfully")

  add_vector_extension()
  logging.info("You add vector extention to postgres")



app = FastAPI(lifespan=lifespan)


@app.get('/')
def get_entry():
  return {
    "message": "welcome to X-RAG VISION API",
    'version': APP_VERSION
  }

app.include_router(file_route)
app.include_router(rag_route)

handler = Mangum(app)