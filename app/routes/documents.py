from fastapi import APIRouter, File, UploadFile

from app.crud.doc_load import FileService

file_route = APIRouter()


file_service = FileService()

@file_route.post("/file")
async def upload_pdf(file: UploadFile = File(...)):
    return file_service.upload_pdf(file)

@file_route.delete("/files")
async def delete_all_pdfs():
    file_service.delete_all_pdfs()
    return {"message": "All PDFs deleted from bucket"}

@file_route.delete("/files/{file_id}")
async def delete_all_pdfs(file_id: str):
    file_service.delete_file(file_id=file_id)
    return {"message": "All PDFs deleted from bucket"}