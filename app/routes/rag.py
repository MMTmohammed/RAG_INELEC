from fastapi import APIRouter, Form

from app.crud.doc_load import FileService
from app.services.chat_service import RagService


rag_route = APIRouter()

file_service = FileService()

@rag_route.post("/generate")
async def generate_answer(query: str = Form(...), image_path: str = Form(...), pdf_path: str = Form(...)):
    if file_service.count_files() == 0:
        return {"message": "No documents found in the database for generation"}

    rag_service = RagService(query=query, image_path=image_path, pdf_path=pdf_path)
    response = rag_service.run()
    return {"response": response}