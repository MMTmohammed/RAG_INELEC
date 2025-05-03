from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Annotated
from app.config.database_mongo import db_fs
from app.schema.schema import list_serial, individual_serial
from app.models.models import PdfDocument
from bson import ObjectId

document_route = APIRouter()



@document_route.get('/document/{id}')
def load_file(id: int):
  load = individual_serial(db_fs.find_one({"_id": ObjectId(id)}))
  return load


@document_route.get('/documents')
def load_files():
  load = list_serial(db_fs.find())
  return load


@document_route.post("/upload")
def upload_file(file: PdfDocument):
  db_fs.open_upload_stream(filename=file.pdf_name)

    

@document_route.delete('/delete/{id}')
def delete_file(id: int):
  db_fs.delete(file_id=ObjectId(id))
