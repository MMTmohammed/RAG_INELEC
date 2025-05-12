from app.rag.indexing import DocumentLoader
from app.rag.retriever import Retriever
from app.rag.generator import Generator
from app.rag.prompt import prompt_template
from app.utils.utils import get_env_variable
from app.crud.chat_history import add_chat_history, get_chat_history
from app.database.mongo import bucket

from langchain_core.output_parsers import StrOutputParser
from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain

import uuid



MODEL_NAME = get_env_variable('MODEL_NAME')
CHUNK_SIZE = get_env_variable('CHUNK_SIZE')
CHUNK_OVERLAP = get_env_variable('CHUNK_OVERLAP')












