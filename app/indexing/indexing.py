from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_postgres import PGVector




class DocumentLoader:
  def __init__(self, pdf_path: str, model_name: str, chunk_size: int, chunk_overlap: int):
    self.pdf_path = pdf_path
    self.chunk_size = chunk_size
    self.chunk_overlap = chunk_overlap 
    self.model_name = model_name

  def get_embedding_model(self):
    embedding_model = OllamaEmbeddings(model=self.model_name)
    return embedding_model

  def load_pdf(self):
    loader = PyMuPDFLoader(self.pdf_path)
    document = loader.load()
    return document

  def split_pdf(self):
    document = self.load_pdf()
    embedding = self.get_embedding_model()

    pdf_splitter = RecursiveCharacterTextSplitter(
      chunk_size=self.chunk_size,
      chunk_overlap=self.chunk_overlap,
    )
    
    chunks = pdf_splitter.split_documents(documents=document, embedding=embedding)
    return chunks
  
  def save_to_pgvector(self):
    pass


  def metadta(self):
    chunks = self.split_pdf()
    documents = self.load_pdf()

    metadata = {
      'source': self.pdf_path,
      'chunks_size': len(chunks),
      'document_size': len(documents)
    }
    return metadata
  
