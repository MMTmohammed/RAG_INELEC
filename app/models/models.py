from pydantic import BaseModel
from datetime import datetime




class PdfDocument(BaseModel):
    pdf_name: str
    pdf_content: bytes


class UPdatePdfDocument(BaseModel):
    pdf_name: str = None
    pdf_time: int = int(datetime.timestamp(datetime.now())) | None
    pdf_content: bytes = None


class ChatHistory(BaseModel):
    session_id: str
    user_query: str
    model_answer: str
    model_name: str
    created_at: int = int(datetime.timestamp(datetime.now()))