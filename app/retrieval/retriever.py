from langchain_postgres import PGVector
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import PyMuPDFLoader

import pymupdf
 

MODLE_NAME = 'mistral:latest'
PERSISTE_DIR = "/home/mhmt/Documents/projects/RAG_INELEC/artifacts/data/vector_database"


embedding_model = OllamaEmbeddings(model=MODLE_NAME)



  



