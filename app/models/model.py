from app.database.postgres import conn, cur



def create_table():
  cur = conn.cursor()
  cur.execute(
    '''
    CREATE TABLE IF NOT EXISTS chat_history (
        id SERIAL PRIMARY KEY,
        session_id TEXT,
        user_query TEXT,
        ai_response TEXT,
        model TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )'''
  )
  conn.commit()


def add_vector_extension():
  cur.execute('CREATE EXTENSION IF NOT EXISTS vector;')
  conn.commit()