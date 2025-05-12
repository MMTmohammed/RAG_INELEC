from app.database.mongo import bucket, db
from bson import ObjectId



def upload_file(file_path: str, file_name: str):
  with open(file_path, 'rb') as file:
    bucket.upload_from_stream(filename=file_name, source=file)


def delete_file_by_id(file_id: str):
  oid = ObjectId(file_id)
  bucket.delete(file_id=oid)
  
def delete_files():
  db.fs.files.delete_many({})


def downlaod_file(file_name: str, destination: str):
  with open(destination, 'wb') as file:
    bucket.download_to_stream_by_name(filename=file_name, destination=file)


def count_file():
  file_count = db.fs.files.count_documents({})
  return file_count