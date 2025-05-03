from pymongo import MongoClient
import gridfs

import os
from dotenv import load_dotenv

load_dotenv()
URL = os.getenv("MONGODB_URL")
mongodb_name = os.getenv('MONGODB_NAME')

client = MongoClient(URL)

db = client[mongodb_name]
bucket = gridfs.GridFSBucket(db)
fs = db.fs