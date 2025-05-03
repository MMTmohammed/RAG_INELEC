from langchain_postgres import PGVector
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import PyMuPDFLoader

import pymupdf
 



class Retriever:
  def __init__(self, model_name: str):
    self.model_name = model_name


  def get_embedding_model(self):
    embedding_model = OllamaEmbeddings(model=self.model_name)
    return embedding_model
  
  



  



