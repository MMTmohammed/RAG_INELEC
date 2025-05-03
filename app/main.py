from fastapi import FastAPI

from app.routes.entry import entry_route
from app.routes.document import document_route
from app.routes.chatHistory import chat_history_router

app = FastAPI()


app.include_router(entry_route)
app.include_router(document_route)
app.include_router(chat_history_router)


# @app.on_event('startup')
# def startup_event():
#   """
#   This function is called when the application starts up.
#   It can be used to perform any initialization tasks, such as connecting to a database or loading configuration files.
#   """
#   print("Starting up the application...")
