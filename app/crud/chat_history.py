from app.database.postgres import conn, cur


def insert_to_table(session_id, user_query, ai_response, model, table_name: str):
    try:
        cur.execute(
            f'INSERT INTO {table_name} (session_id, user_query, ai_response, model) VALUES (%s, %s, %s, %s)',
            (session_id, user_query, ai_response, model)
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Insert error:", e)


def get_chat_history(session_id, table_name: str): 
    try:
        cur.execute(
            f'SELECT * FROM {table_name} WHERE session_id = %s ORDER BY created_at',
            (session_id,)
        )
        messages = []
        for row in cur.fetchall():
            messages.extend([
                {'role': 'system', 'content': row[3]},  # Adjust as needed
                {'role': 'human', 'content': row[2]}
            ])
        return messages
    except Exception as e:
        conn.rollback()
        print("Fetch error:", e)
        return []