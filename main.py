from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Welcome to FastAPI"}

@app.get("/version")
def version() -> str:
    return  "1.0"
