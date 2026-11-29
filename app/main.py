from dotenv import load_dotenv
load_dotenv()
import os
import tempfile
import uuid

from fastapi.responses import FileResponse

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from app import cache, rag

app = FastAPI(title="Chat with your PDF (RAG)", version="1.0.0")


class AskRequest(BaseModel):
    doc_id: str
    question: str


@app.get("/health")
def health():
    return {"status": "ok", "cache": cache.backend()}


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")
    doc_id = uuid.uuid4().hex[:12]
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        path = tmp.name
    try:
        chunks = rag.index_pdf(doc_id, path)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    finally:
        os.remove(path)
    return {"doc_id": doc_id, "chunks": chunks}


@app.post("/ask")
def ask(req: AskRequest):
    if not rag.has_doc(req.doc_id):
        raise HTTPException(status_code=404, detail="Unknown doc_id. Upload a PDF first.")
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question is empty.")

    cached = cache.get_cached(req.doc_id, req.question)
    if cached:
        return {"answer": cached, "cached": True}

    result = rag.answer_question(req.doc_id, req.question)
    cache.set_cached(req.doc_id, req.question, result["answer"])
    return {**result, "cached": False}
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(os.path.join(os.path.dirname(_file_), "static", "index.html"))