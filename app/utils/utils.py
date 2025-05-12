import os 
from dotenv import load_dotenv



def get_env_variable(env_name: str):
  load_dotenv()
  value = os.getenv(env_name)
  if value is None:
    raise ValueError(f"Environment variable {env_name} not found")
  return value 


