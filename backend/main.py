from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models import books

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173'],
)

@app.get("/books")
def getBooks():
    return books