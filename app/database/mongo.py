from pymongo import MongoClient
from gridfs import GridFSBucket

import os
from dotenv import load_dotenv

load_dotenv()
MONGODB_URL = os.getenv("MONGODB_URL")
MONGODB_NAME = os.getenv("MONGODB_NAME")
# MONGODB_URL="mongodb://myuser:mypassword@localhost:27017/"
# MONGODB_NAME="mongo_database"
client = MongoClient(MONGODB_URL)

db = client[MONGODB_NAME]
bucket = GridFSBucket(db)