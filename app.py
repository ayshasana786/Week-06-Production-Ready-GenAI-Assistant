import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from rag.rag_chain import ask_question
from rag.document_processor import process_document
from rag.vector_store import add_documents_to_vector_store

load_dotenv()


app = FastAPI(
    title="DStarix AI Assistant",
    description="Production-Ready Generative AI Assistant",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "DStarix AI Assistant is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    allowed_extensions = [".pdf", ".txt"]

    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    upload_folder = Path("uploads")
    upload_folder.mkdir(exist_ok=True)

    file_path = upload_folder / file.filename

    file_content = await file.read()

    with open(file_path, "wb") as output_file:
        output_file.write(file_content)

    chunks = process_document(str(file_path))

    add_documents_to_vector_store(chunks)

    return {
        "message": "Document uploaded and indexed successfully.",
        "filename": file.filename,
        "chunks": len(chunks)
    }


@app.post("/chat")
def chat(request: ChatRequest):

    answer = ask_question(request.message)

    return {
        "answer": answer
    }