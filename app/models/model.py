from app.database.postgres import conn, cur



def create_tabel_chat_history(table_name: str):
  cur.execute(f"""
              CREATE TABLE IF NOT EXISTS {table_name}(
              id SERIAL PRIMARY KEY,
              session_id VARCHAR,
              user_query VARCHAR,
              model_answer VARCHAR,
              model_name VARCHAR,
              created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
              """)
  conn.commit()


def add_vector_extension():
  cur.execute('CREATE EXTENSION IF NOT EXISTS vector;')
  conn.commit()