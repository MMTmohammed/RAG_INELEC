from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from datetime import datetime


class IndexerSetting(BaseSettings):
   



class ChatHistory(BaseModel):
    session_id: str
    user_query: str
    model_answer: str
    model_name: str
    created_at: int = int(datetime.timestamp(datetime.now()))



class PdfDocument(BaseModel):
    pdf_name: str
    pdf_content: bytes

class UPdatePdfDocument(BaseModel):
    pdf_name: str = None
    pdf_time: int = int(datetime.timestamp(datetime.now())) | None
    pdf_content: bytes = None



def individual_serial(pdfdocument) -> dict: 
  return {
    'id': str(pdfdocument['_id']),
    'pdf_name': pdfdocument['pdf_name'],
    'pdf_content': pdfdocument['pdf_content']
  }


def list_serial(pdfdocuments):
  return [individual_serial(pdfdocument) for pdfdocument in pdfdocuments]