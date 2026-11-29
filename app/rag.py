"""RAG pipeline: PDF -> chunks -> embeddings (PyTorch) -> FAISS -> OpenAI answer (LangChain)."""
import os

EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
LLM_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

_embeddings = None
_stores: dict = {}  # doc_id -> FAISS vector store


def _get_embeddings():
    # sentence-transformers runs on PyTorch
    global _embeddings
    if _embeddings is None:
        from langchain_huggingface import HuggingFaceEmbeddings

        _embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    return _embeddings


def index_pdf(doc_id: str, pdf_path: str) -> int:
    """Load a PDF, split it into chunks, embed them and store in FAISS."""
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_community.vectorstores import FAISS
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    pages = PyPDFLoader(pdf_path).load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = splitter.split_documents(pages)
    if not chunks:
        raise ValueError("No text found in this PDF.")
    _stores[doc_id] = FAISS.from_documents(chunks, _get_embeddings())
    return len(chunks)


def has_doc(doc_id: str) -> bool:
    return doc_id in _stores


def answer_question(doc_id: str, question: str, k: int = 4) -> dict:
    """Search the top-k chunks and ask the OpenAI model to answer from them only."""
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_openai import ChatOpenAI

    docs = _stores[doc_id].similarity_search(question, k=k)
    context = "\n\n".join(d.page_content for d in docs)

    prompt = ChatPromptTemplate.from_template(
        "Answer the question using only the context below. "
        "If the answer is not in the context, say you don't know.\n\n"
        "Context:\n{context}\n\nQuestion: {question}"
    )
    llm = ChatOpenAI(model=LLM_MODEL, temperature=0, base_url=os.getenv("OPENAI_BASE_URL") or None)
    reply = (prompt | llm).invoke({"context": context, "question": question})

    pages = sorted({d.metadata.get("page", 0) + 1 for d in docs})
    return {"answer": reply.content, "source_pages": pages}
