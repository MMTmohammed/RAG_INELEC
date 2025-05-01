from langchain_ollama import ChatOllama

MODLE_NAME = 'mistral:latest'
TEMPERATURE = 0.2
MAX_TOKENS = 512


model = ChatOllama(model=MODLE_NAME,
                   temperature=TEMPERATURE,
                   max_tokens=MAX_TOKENS)