from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.models.model import create_tabel_chat_history, add_vector_extension
from app.utils.logger import logging
from app.routes.entry import entry_route
from app.routes.document import document_route
from app.routes.rag import rag_route


# app = FastAPI()
TABLE_NAME = 'chat_history'

@asynccontextmanager
def lifespan(app: FastAPI):
  create_tabel_chat_history(table_name=TABLE_NAME)
  logging.info("Creating chat history table successfully")

  add_vector_extension()
  logging.info("You add vector extention to postgres")



app = FastAPI(lifespan=lifespan)

app.include_router(entry_route)
app.include_router(document_route)
app.include_router(rag_route)

