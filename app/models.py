from pydantic import BaseModel
from bson.binary import Binary
from pathlib import Path


class PdfDocument(BaseModel):
    """
    Modlel for PDF document
    """
    pdf_name: str
    pdf_content: Binary
    







path_pdf = "/home/mhmt/Documents/projects/RAG_INELEC/app/pdf_test.pdf"

# with open(path_pdf, 'rb') as pdf_file:
#     pdf_data = pdf_file.read()

data = Path(path_pdf).stat().st_size
# gridfs_data.upload_from_stream(source=pdf_data, filename="pdf_test.pdf",)
print(f'ths size of file is {data / 1048576 :.2f} MB')