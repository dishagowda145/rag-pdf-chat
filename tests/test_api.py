from fastapi.testclient import TestClient

from app import cache, rag
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_upload_rejects_non_pdf():
    r = client.post("/upload", files={"file": ("a.txt", b"hello", "text/plain")})
    assert r.status_code == 400


def test_ask_unknown_doc():
    r = client.post("/ask", json={"doc_id": "nope", "question": "hi"})
    assert r.status_code == 404


def test_ask_uses_cache(monkeypatch):
    monkeypatch.setattr(rag, "has_doc", lambda _id: True)
    cache.set_cached("doc1", "what is this?", "A test answer")
    r = client.post("/ask", json={"doc_id": "doc1", "question": "what is this?"})
    assert r.status_code == 200
    assert r.json() == {"answer": "A test answer", "cached": True}


def test_ask_empty_question(monkeypatch):
    monkeypatch.setattr(rag, "has_doc", lambda _id: True)
    r = client.post("/ask", json={"doc_id": "doc1", "question": "   "})
    assert r.status_code == 400
