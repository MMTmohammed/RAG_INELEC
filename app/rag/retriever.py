from langchain_postgres import PGVector


class Retriever:
  def __init__(self, 
               user_query: str, 
               top_k: int,
               pgvector: PGVector,
               search_type: str = "mmr"):
    self.user_query = user_query
    self.top_k = top_k
    self.pgvector = pgvector
    self.search_type = search_type

  
  def retriever(self):
    ret = self.pgvector.as_retriever(search_type=self.search_type,
                                     search_kwargs=self.top_k)
    content = ret.invoke(self.user_query)
    return content 

  
  



  



