import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/about")
def about():
    return {
        "name": os.getenv("STUDENT_NAME"),
        "id": os.getenv("STUDENT_ID"),
        "class": os.getenv("CLASS_NAME")
    }