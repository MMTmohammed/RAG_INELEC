from app.rag.indexing import Indexer
from app.rag.retriever import Retriever
from app.rag.generator import Generator
from app.vision_model.model_vision import DiseaseDetect
from app.rag.prompt import prompt_template
from app.utils.utils import get_env_variable
from app.crud.chat_history import insert_to_table, get_chat_history
from app.utils.logger import logging
from app.database.postgres import vector_conn

from langchain_core.output_parsers import StrOutputParser

from uuid import uuid4


class RagService:
    def __init__(self, query: str, image_path: str, pdf_path: str):
        self.query = query
        self.image_path = image_path
        self.pdf_path = pdf_path
        self.session_id = str(uuid4())

        # Load envs
        self.CHAT_MODEL_NAME = get_env_variable('CHAT_MODEL_NAME')
        self.EMBED_MODEL_NAME = get_env_variable("EMBED_MODEL_NAME")
        self.PG_VECTOR_COLLECTION_NAME = get_env_variable("PG_VECTOR_COLLECTION_NAME")
        self.PG_TABLE_NAME = get_env_variable("PG_TABLE_NAME")
        self.VISION_MODEL_WIGHT = get_env_variable("VISION_MODEL_WIGHT")
        self.CHUNK_SIZE = int(get_env_variable('CHUNK_SIZE'))
        self.CHUNK_OVERLAP = int(get_env_variable('CHUNK_OVERLAP'))

    def run(self):
        indexer = Indexer(
            doc_path=self.pdf_path,
            model_name=self.EMBED_MODEL_NAME,
            chunk_size=self.CHUNK_SIZE,
            chunk_overlap=self.CHUNK_OVERLAP,
            pg_vector_conn=vector_conn,
            pg_vector_collection_name=self.PG_VECTOR_COLLECTION_NAME
        )

        vector_store = indexer.save_to_pgvector()
        retriever = Retriever(user_query=self.query, pgvector=vector_store)
        retriever_content = retriever.retriever()
        logging.info(f"Retrieve {len(retriever_content)} documents from the vector database")

        chat_model = Generator(self.CHAT_MODEL_NAME).get_chat_model()
        disease_detect = DiseaseDetect(
            image_path=self.image_path,
            vision_model_name=self.VISION_MODEL_WIGHT
        )
        logging.info(f"Extract the disease type : {disease_detect} from image {self.image_path}")

        chat_history = get_chat_history(self.session_id)

        chain = prompt_template | chat_model | StrOutputParser()
        logging.info('Crate chain successfully')

        response = chain.invoke({
            "content": retriever_content,
            "disease": disease_detect,
            "chat_history": chat_history
        })

        logging.info("Insert chat history to the database")
        insert_to_table(
            session_id=self.session_id,
            user_query=self.query,
            ai_response=response,
            model=self.CHAT_MODEL_NAME
        )

        return response