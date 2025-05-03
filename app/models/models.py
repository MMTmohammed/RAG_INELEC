from pydantic import BaseModel
from datetime import datetime



class PdfDocument(BaseModel):
    pdf_name: str
    pdf_content: bytes


class UPdatePdfDocument(BaseModel):
    pdf_name: str = None
    pdf_time: int = int(datetime.timestamp(datetime.now())) | None
    pdf_content: bytes = None