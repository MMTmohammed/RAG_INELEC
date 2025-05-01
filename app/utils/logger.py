import logging
from pathlib import Path 
from datetime import datetime

FILE_NAME = f'{datetime.now().strftime('%d-%H:%M:%S')}.log'

LOG_PATH = Path().cwd() / "/home/mhmt/Documents/projects/RAG_INELEC/artifacts/logs" 
LOG_PATH.mkdir(parents=True, exist_ok=True)

lOG_PATH_FILE = LOG_PATH / FILE_NAME

logging.basicConfig(
  filename=lOG_PATH_FILE,
  format= "[ %(levelname)s ] -%(filename)s- : %(message)s",
  level=logging.INFO
)
