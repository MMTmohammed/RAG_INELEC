def individual_serial(pdfdocument) -> dict: 
  return {
    'id': str(pdfdocument['_id']),
    'pdf_name': pdfdocument['pdf_name'],
    'pdf_content': pdfdocument['pdf_content']
  }


def list_serial(pdfdocuments):
  return [individual_serial(pdfdocument) for pdfdocument in pdfdocuments]