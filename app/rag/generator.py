from langchain_ollama import ChatOllama



class Generator():
  def __init__(self, model_name: str):
    self.model_name = model_name

  def get_chat_model(self):
    return ChatOllama(model=self.model_name)