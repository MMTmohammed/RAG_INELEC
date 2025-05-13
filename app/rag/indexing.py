from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_postgres import PGVector
from app.utils.logger import logging



class Indexer():
  def __init__(self, 
               doc_path: str, 
               model_name: str, 
               chunk_size: int, 
               chunk_overlap: int,
               pg_vector_conn: str, 
               pg_vector_collection_name: str):
    
    self.doc_path = doc_path
    self.chunk_size = chunk_size
    self.chunk_overlap = chunk_overlap 
    self.model_name = model_name
    self.pg_vector_conn = pg_vector_conn
    self.pg_vector_collection_name = pg_vector_collection_name


  def get_embedding_model(self):
    return OllamaEmbeddings(model=self.model_name)

  def load_doc(self):
    loader = PyMuPDFLoader(self.doc_path)
    doc = loader.load()
    logging.info("Load the documents")
    return doc
  
  def split_doc(self):
    doc = self.load_doc()

    doc_splitter = RecursiveCharacterTextSplitter(
      chunk_size=self.chunk_size,
      chunk_overlap=self.chunk_overlap,
    )
    
    chunks = doc_splitter.split_documents(documents=doc)
    logging.info(f'Split document into: {len(chunks)} chunks')
    return chunks
  
  def save_to_pgvector(self):
    doc = self.split_doc()
    embedding_model = self.get_embedding_model()

    vector_store = PGVector.from_documents(
      documents=doc,
      embedding=embedding_model,
      connection=self.pg_vector_conn,
      collection_name=self.pg_vector_collection_name
    )
    logging.info(f'Save the vector into vecto base : <{self.pg_vector_collection_name}> is Seccessfully')
    return vector_store
  
  def get_embed_size(self): 
    embedding_model = self.get_embedding_model()
    chunks = self.split_doc()
    chunk = chunks[0].page_content
    embed_size = embedding_model.embed_query(chunk)
    return len(embed_size)


  def metadta(self):
    chunks = self.split_doc()
    doc = self.load_doc()
    return {
      'Collection name': self.pg_vector_collection_name,
      'Source': self.doc_path,
      'Number of documents ': len(doc),
      'Number of chunks': len(chunks),
      'Size of embedding model': self.get_embed_size()
    }