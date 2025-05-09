import psycopg2
from app.database.mongo import fs, bucket
import pymupdf


pdf_path = "/home/mhmt/Documents/projects/RAG_INELEC/app/artifacts/data/raw data/Chest X-Rays for Medical Students _ CXRs Made Easy.pdf"

with open(pdf_path, 'br') as doc: 
  doc_data = doc.read()



# def add_documents(document: bytes):
#   bucket.upload_from_stream()

# bucket.upload_from_stream() 
67