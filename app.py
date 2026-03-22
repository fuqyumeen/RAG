from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware   # ✅ ADD THIS

import shutil
import os

from rag.parser import extract_text
from rag.chunker import chunk_text
from rag.vectordb import store_chunks
from rag.retriever import retrieve
from rag.generator import generate_answer

app = FastAPI()

# ✅ ADD THIS BLOCK RIGHT HERE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload(file: UploadFile):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    chunks = chunk_text(text)

    store_chunks(chunks, file.filename)

    return {"message": "Document processed successfully"}

@app.get("/query")
def query(q: str):
    docs = retrieve(q)
    answer = generate_answer(q, docs)

    return {"answer": answer}

@app.get("/query")
def query(q: str, mode: str = "local"):
    docs = retrieve(q)
    answer = generate_answer(q, docs, mode)

    return {"answer": answer}