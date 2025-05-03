from fastapi import APIRouter
from app.config.database_pg import conn, cur
from app.models.models import ChatHistory

from dotenv import load_dotenv
import os 

load_dotenv()

POSTGRES_DB_NAME = os.getenv("POSTGRES_DB_NAME")

chat_history_router = APIRouter()

@chat_history_router.get("/chathistory/{session_id}")
def get_chat_history(session_id: int):
  cur.execute(f'SELECT * FROM {POSTGRES_DB_NAME} WHERE session_id = %s ORDER BY created_at', (session_id))
  message = []
  for row in cur.fetchall():
    message.extend[{
      {'role': 'system', 'content': row[0]},
      {'role': 'humane', 'content': row[2]}
    }]
  conn.close()
  return message

@chat_history_router.post('/add/chathistory')
def add_chat_history(chathistory: ChatHistory):
  cur.execute(f'INSERT INTO {POSTGRES_DB_NAME} (session_id, user_query, model_answer, model_name, created_at) VALUES'
              (chathistory['session_id'], chathistory['user_query'], 
               chathistory['model_answer'], chathistory['model_name'],
               chathistory['created_at']))
  conn.commit()
  conn.close()