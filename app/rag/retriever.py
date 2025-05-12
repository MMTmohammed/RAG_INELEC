from langchain_postgres import PGVector


class Retriever:
  def __init__(self, 
               user_query: str, 
               pgvector: PGVector,
               top_k: int|None = 1,
               search_type: str|None = 'mmr'):
    self.user_query = user_query
    self.top_k = top_k
    self.pgvector = pgvector
    self.search_type = search_type

  
  def retriever(self):
    pg_vect = self.pgvector
    ret = pg_vect.as_retriever(
      search_type=self.search_type, 
      search_kwargs={'k': self.top_k}
      )
    return ret.invoke(self.user_query) 