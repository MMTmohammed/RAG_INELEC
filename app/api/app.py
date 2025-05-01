import os 

from fastapi import FastAPI
from utils import get_env_variable



app = FastAPI()

APP_VERSION = get_env_variable("APP_VERSION")

@app.get("/")
def welcome_page():
  return {"app": "RAG vision for X-ray image analysis", "version": f"{APP_VERSION}v"}