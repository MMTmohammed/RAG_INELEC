from pymongo import MongoClient, database
from pymongo.errors import PyMongoError
import gridfs
from app.utils.logger import logging



URL = "mongodb://myuser:mypassword@localhost:27017/"
DATABASE_NAME = "new_database"



def mongo_conn():
  try:
    client = MongoClient(URL)
    db = client[DATABASE_NAME]
    logging.info(f'Connected to MongoDB database: {DATABASE_NAME}')
    return db 
  except PyMongoError as e:
    logging.error(f'Fiald to connect to MongoDB: {e}')
  



def mongo_gridfs(database: database.Database):
  try:
    gridfs_bucket = gridfs.GridFSBucket(database)
    logging.info(f"You create Mongo bucket seccefully on database: {DATABASE_NAME}")
    return gridfs_bucket
    
  except PyMongoError as e:
    logging.error(f"Faild to connect to MongoDB: {e}")

def mongo_db():
  return mongo_conn()
