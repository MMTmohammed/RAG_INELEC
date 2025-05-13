from app.database.mongo import bucket
from fastapi import HTTPException, UploadFile
from bson.objectid import ObjectId

class FileService:
    def __init__(self):
        self.bucket = bucket

    def count_files(self) -> int:
        return self.bucket.find().count()

    # def get_file(self, filename: str):
    #     file = self.bucket.find_one({"filename": filename})
    #     if not file:
    #         raise HTTPException(status_code=404, detail="File not found")
    #     return file

    def delete_file(self, file_id: str):
        try:
            self.bucket.delete(ObjectId(file_id))
        except Exception:
            raise HTTPException(status_code=404, detail="File not found or already deleted")

    def delete_all_pdfs(self):
        for file in self.bucket.find():
            self.bucket.delete(file._id)

    def upload_pdf(self, file: UploadFile):
        if not file.filename.endswith(".pdf"):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")

        # Upload new PDF
        contents = file.file.read()
        file_id = self.bucket.upload_from_stream(file.filename, contents)

        return {
            "filename": file.filename,
            "file_id": str(file_id),
            "message": "PDF uploaded successfully"
        }
