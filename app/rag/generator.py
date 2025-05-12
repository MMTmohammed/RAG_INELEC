from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate



class Generator():
  def __init__(self, model_name: str):
    self.model_name = model_name

  def get_chat_model(self):
    chat_model = ChatOllama(model=self.model_name)
    return chat_model