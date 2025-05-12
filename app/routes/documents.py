from fastapi import APIRouter, UploadFile, File, HTTPException
from bson import ObjectId

from app.database.mongo import bucket, db
from app.schemas.schema import list_serial, individual_serial
from app.crud.doc_load import delete_doc_by_id, delete_docs

file_route = APIRouter()




@file_route.get('/files/{file_id}')
def load_file(file_id: int):
  load = individual_serial(db.fs.find_one({"id": ObjectId(file_id)}))
  return load


@file_route.get('/files')
def load_files():
  load = list_serial(bucket.find())
  return load


@file_route.post("/files")
def upload_file(file: Pdffile):
  bucket.open_upload_stream(filename=file.pdf_name)

    

@file_route.delete('/files/{file_id}')
def delete_file(file_id: int):
  delete_doc_by_id(file_id)
  return {"message": "File deleted successfully"}

@file_route.delete('/files')
def delete_files():
  delete_docs()
  return {"message": "All files deleted successfully"}