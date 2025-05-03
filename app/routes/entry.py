from fastapi import APIRouter
from dotenv import load_dotenv
import os

load_dotenv()
app_version = os.getenv('APP_VERSION')

entry_route = APIRouter()

@entry_route.get('/')
def get_entry():
  return {
    "message": "welcome to X-RAG VISION API",
    'version': app_version
  }