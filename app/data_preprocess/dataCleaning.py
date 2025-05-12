import pymupdf
from pathlib import Path 



def delete_first_pages(pdf_path: str, range_page: int):
  raw_doc = pymupdf.open(pdf_path)
  doc = raw_doc.delete_pages(from_page=0, to_page=range_page)
  return doc.save(pdf_path)
