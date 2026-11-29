# 📄 Chat with Your PDF — RAG-Based Question Answering

An AI-powered PDF Question Answering System built using Python, FastAPI, LangChain, FAISS, and OpenAI.

Upload a PDF document and ask questions in natural language. The application retrieves relevant information from the document and generates context-aware answers with source page references using Retrieval-Augmented Generation (RAG).

## ✨ Features

- Upload PDF documents through a REST API.
- Extract and process PDF text automatically.
- Split documents into smaller overlapping chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve embeddings using FAISS.
- Retrieve the top 4 relevant chunks for each question.
- Generate AI-powered answers using OpenAI.
- Provide source page references with answers.
- Cache repeated questions using Redis.
- Automatically fall back to in-memory caching.
- Compare LangChain and LlamaIndex implementations.
- Interactive API documentation using Swagger UI.
- Docker and Docker Compose support.
- Automated testing and Docker builds using GitHub Actions.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| LangChain | PDF processing and RAG pipeline |
| LlamaIndex | Alternative RAG implementation |
| PyTorch | Embedding model execution |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector similarity search |
| OpenAI API | AI answer generation |
| Redis | Answer caching |
| Docker | Containerization |
| Docker Compose | Service orchestration |
| GitHub Actions | CI/CD automation |
| Pytest | Automated testing |

## 🏗️ System Architecture

text
PDF Document
     |
     v
PDF Text Extraction
     |
     v
Text Chunking
     |
     v
Sentence Transformers
     |
     v
Text Embeddings
     |
     v
FAISS Vector Database
     |
     v
User Question
     |
     v
Similarity Search
     |
     v
Top 4 Relevant Chunks
     |
     v
OpenAI LLM
     |
     v
Context-Aware Answer
     |
     v
Answer + Page References


## ⚙️ How It Works

1. *PDF Upload:* User uploads a PDF through the FastAPI endpoint.
2. *Text Extraction:* Text is extracted from the uploaded PDF.
3. *Chunking:* The document is split into smaller text chunks.
4. *Embedding Generation:* PyTorch and Sentence Transformers convert chunks into vector embeddings.
5. *Vector Storage:* FAISS stores embeddings for efficient similarity search.
6. *Retrieval:* The system retrieves the top 4 relevant chunks based on the user's question.
7. *Answer Generation:* Retrieved context and the question are sent to the OpenAI API.
8. *Response:* The application returns an answer with source page references.

## 📁 Project Structure

text
rag-pdf-chat/
│
├── app/
│   ├── main.py
│   ├── rag.py
│   ├── cache.py
│   └── llama_index_demo.py
│
├── tests/
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-test.txt
└── README.md


## 🚀 Getting Started

### Prerequisites

- Python 3.11
- OpenAI API Key
- Git
- Docker (optional)

### 1. Clone the Repository

bash
git clone https://github.com/YOUR_USERNAME/rag-pdf-chat.git
cd rag-pdf-chat


### 2. Create a Virtual Environment

*Windows:*

bash
python -m venv .venv
.venv\Scripts\activate


*Linux / macOS:*

bash
python -m venv .venv
source .venv/bin/activate


### 3. Install Dependencies

bash
pip install -r requirements.txt


### 4. Configure Environment Variables

Create a .env file:

bash
cp .env.example .env


Add your OpenAI API key:

env
OPENAI_API_KEY=your_openai_api_key


### 5. Run the Application

bash
uvicorn app.main:app --reload


Open the following URL:

http://localhost:8000/docs

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check application health |
| POST | /upload | Upload and process PDF |
| POST | /ask | Ask questions about PDF |

### Upload PDF

bash
curl -X POST http://localhost:8000/upload \
  -F "file=@sample.pdf"


Example response:

json
{
  "doc_id": "abc123def456",
  "chunks": 42
}


### Ask a Question

bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{
    "doc_id": "abc123def456",
    "question": "What is this document about?"
  }'


Example response:

json
{
  "answer": "The document discusses ...",
  "source_pages": [1, 2],
  "cached": false
}


## 🐳 Run with Docker

Configure your .env file with your OpenAI API key.

Build and start the containers:

bash
docker compose up --build


Access the API:

http://localhost:8000/docs

Stop the containers:

bash
docker compose down


## 🔄 LlamaIndex Implementation

This project also includes an alternative RAG implementation using LlamaIndex.

Run it using:

bash
python -m app.llama_index_demo sample.pdf "What is this document about?"


This implementation allows comparison between LangChain and LlamaIndex for document-based question answering.

## 🧪 Testing

Install testing dependencies:

bash
pip install -r requirements-test.txt


Run tests:

bash
pytest -q


## 🔄 CI/CD Pipeline

GitHub Actions automates the development workflow.

The workflow:

1. Runs on pushes to the main branch and pull requests.
2. Sets up Python 3.11.
3. Installs project dependencies.
4. Executes automated tests using Pytest.
5. Builds the Docker image.

## ⚡ Performance & Implementation Notes

- The first run downloads the embedding model (approximately 90 MB).
- Redis caches repeated questions.
- An in-memory fallback is available when Redis is unavailable.
- FAISS vector stores are maintained in memory.
- Uploaded document indexes reset when the server restarts.

## 🔮 Future Improvements

- [ ] Build a React-based frontend.
- [ ] Support multiple PDF uploads.
- [ ] Add persistent vector database storage.
- [ ] Implement user authentication.
- [ ] Add conversation history.
- [ ] Support DOCX and TXT documents.
- [ ] Implement streaming AI responses.
- [ ] Deploy the application to AWS or Azure.
- [ ] Add RAG evaluation and retrieval accuracy metrics.

## 🎯 Learning Outcomes

- Understanding Retrieval-Augmented Generation (RAG).
- Working with Large Language Models (LLMs).
- Semantic search and vector embeddings.
- PDF processing and document chunking.
- Building REST APIs using FastAPI.
- Integrating OpenAI APIs.
- Working with FAISS vector databases.
- Implementing caching with Redis.
- Containerization using Docker.
- Automated testing and CI/CD with GitHub Actions.
- Comparing LangChain and LlamaIndex.

## 👩‍💻 Author

*Disha A*

BCA Graduate | Python Developer | AI & Generative AI Enthusiast

- GitHub: https://github.com/dishagowda145
- LinkedIn: https://linkedin.com/in/disha-a-85b92934b

---

⭐ If you find this project interesting, consider giving the repository a star!

*Built with Python, RAG, and Generative AI.*
