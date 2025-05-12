from fastapi import APIRouter
import uuid

from app.crud.chat_history import get_chat_history, add_chat_history
from app.rag.prompt import prompt_template
from app.rag.indexing import Indexer
from app.rag.retriever import Retriever
from app.rag.generator import Generator

rag_route = APIRouter()


indexer = Indexer(
  doc_path=,
  model_name=,
  chunk_size=,
  chunk_overlap=,
  pg_vector_collection_name=,
  pg_vector_conn=
)

retriever = Retriever(
  user_query=,
  top_k=,
  pgvector=,
  search_type="mmr",
)

generator = Generator(
  prompt=,
  model_name=
)