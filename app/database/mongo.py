from pymongo import MongoClient
import gridfs

import os
from dotenv import load_dotenv

load_dotenv()
MONGODB_URL = os.getenv("MONGODB_URL")
MONGODB_NAME = os.getenv('MONGODB_NAME')

client = MongoClient(MONGODB_URL)

db = client[MONGODB_NAME]
bucket = gridfs.GridFSBucket(db)
fs = db.fs