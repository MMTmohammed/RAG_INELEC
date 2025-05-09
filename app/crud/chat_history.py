from app.database.postgres import conn, cur
from app.models.model import ChatHistory
from utils.utils import get_env_variable


POSTGRES_DB_NAME = get_env_variable("POSTGRES_DB_NAME")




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


def add_chat_history(chathistory: ChatHistory):
  cur.execute(f'INSERT INTO {POSTGRES_DB_NAME} (session_id, user_query, model_answer, model_name, created_at) VALUES'
              (chathistory['session_id'], 
               chathistory['user_query'], 
               chathistory['model_answer'], 
               chathistory['model_name'],
               chathistory['created_at']))
  conn.commit()
  conn.close()
  return f'You insert to {POSTGRES_DB_NAME}'
  