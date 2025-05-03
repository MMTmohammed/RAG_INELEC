from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Annotated
from app.config.database_mongo import bucket, fs
from app.schema.schema import list_serial, individual_serial
from app.models.models import PdfDocument
from bson import ObjectId

document_route = APIRouter()



@document_route.get('/document/{id}')
def load_file(id: int):
  load = individual_serial(fs.find_one({"id": ObjectId(id)}))
  return load


@document_route.get('/documents')
def load_files():
  load = list_serial(bucket.find())
  return load


@document_route.post("/upload")
def upload_file(file: PdfDocument):
  bucket.open_upload_stream(filename=file.pdf_name)

    

@document_route.delete('/delete/{id}')
def delete_file(id: int):
  bucket.delete(file_id=ObjectId(id))
  return {"message": "File deleted successfully"}

@document_route.delete('/deletes')
def delete_files():
  for file in bucket.find():
    bucket.delete(file_id=file._id)
  return {"message": "All files deleted successfully"}