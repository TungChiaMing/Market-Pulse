from fastapi import FastAPI

from project.view import view
from project.line.urls import line_app


app = FastAPI()
#app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(view) # Web View
app.include_router(line_app) # LINE Bot