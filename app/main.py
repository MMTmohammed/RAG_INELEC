from fastapi import FastAPI
from app.utils.utils import get_env_variable
from app.routes.entry import entry_route
from app.routes.document import document_route
app = FastAPI()



app.include_router(document_route)
app.include_router(entry_route)


# @app.on_event('startup')
# def startup_event():
#   """
#   This function is called when the application starts up.
#   It can be used to perform any initialization tasks, such as connecting to a database or loading configuration files.
#   """
#   print("Starting up the application...")
