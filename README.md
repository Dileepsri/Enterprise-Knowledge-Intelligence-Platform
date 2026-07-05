# 🚀 Enterprise AI Knowledge Operations Platform

A production-ready Enterprise Retrieval-Augmented Generation (RAG) platform for intelligent knowledge management over enterprise documents.

Built with FastAPI, LangGraph, Google Gemini, ChromaDB, BM25, LangSmith, and RAGAS, the platform supports document ingestion, hybrid retrieval, conversational AI, workflow orchestration, observability, and automated evaluation through a modular and scalable architecture.

---

## ✨ Key Features

- 📄 Multi-document PDF ingestion and processing
- 🔍 Hybrid Retrieval (Vector Search + BM25)
- 🤖 AI-powered conversational question answering using Google Gemini
- 🧠 Session-based conversation memory
- 🔄 LangGraph workflow orchestration
- 📊 LangSmith tracing and observability
- 📈 Automated RAG Evaluation with RAGAS
- 📑 Evaluation Report Generation (JSON, CSV, HTML)
- ⚡ FastAPI REST APIs
- 🖥️ Streamlit frontend
- 🐳 Docker support
- 🏛️ Modular production-ready software architecture

---

## 🏗️ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Google Gemini 2.5 Flash |
| Orchestration | LangGraph |
| Observability | LangSmith |
| Evaluation | RAGAS |
| Vector Database | ChromaDB |
| Keyword Search | BM25 |
| Embeddings | Google Embeddings |
| Language | Python 3.12 |
| DevOps | Docker, GitHub Actions |

---

## 📌 Project Goals

This project demonstrates the design and implementation of a production-ready Enterprise RAG platform that combines modern AI engineering practices with scalable software architecture. It showcases:
- Hybrid retrieval
- AI workflow orchestration
- Observability
- Evaluation
- Production architecture
- Modular design

---

---

## 🏛️ System Architecture

```
User
   │
   ▼
Streamlit Frontend
   │
   ▼
FastAPI REST API
   │
   ▼
LangGraph Workflow
   │
   ├───────────────┐
   ▼               ▼
Conversation    Hybrid Retrieval
Memory        (Vector + BM25)
                   │
                   ▼
              Google Gemini
                   │
                   ▼
            Final AI Response
```

---

## 🔄 Workflow

1. Upload one or more PDF documents.
2. Extract and chunk document text.
3. Generate vector embeddings.
4. Store embeddings in ChromaDB.
5. Retrieve relevant context using Hybrid Retrieval (Vector Search + BM25).
6. Build prompts through the LangGraph workflow.
7. Generate answers using Google Gemini.
8. Maintain conversational context across user sessions.
9. Evaluate response quality using RAGAS.
10. Generate JSON, CSV, and HTML evaluation reports.

# 📁 Project Structure

```text
AI-Knowledge-Operations-Platform/
│
├── src/
│   ├── api/                 # FastAPI REST APIs
│   ├── services/            # Business logic
│   ├── retrieval/           # Hybrid retrieval (Chroma + BM25)
│   ├── evaluation/          # RAGAS evaluation engine
│   ├── workflows/           # LangGraph workflow
│   ├── memory/              # Conversation memory
│   ├── prompts/             # Prompt templates
│   ├── ingestion/           # Document ingestion
│   ├── vectorstore/         # ChromaDB integration
│   ├── models/              # Request/Response models
│   ├── core/                # Logging, tracing, utilities
│   ├── config/              # Application settings
│   └── main.py
│
├── frontend/                # Streamlit UI
├── data/                    # Uploaded documents
├── reports/                 # Evaluation reports
├── docs/                    # Documentation
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env.example
```

---

# 🏛️ System Architecture

```text
                    User
                      │
                      ▼
               Streamlit Frontend
                      │
                      ▼
                 FastAPI Backend
                      │
         ┌────────────┴────────────┐
         ▼                         ▼
    LangGraph Workflow      Evaluation Engine
         │                         │
         ▼                         ▼
 Hybrid Retrieval              RAGAS Metrics
         │
    ┌────┴─────┐
    ▼          ▼
 ChromaDB     BM25
    │
    ▼
 Google Gemini
    │
    ▼
 Conversation Memory
    │
    ▼
 LangSmith Tracing
```

---

# 🔄 Request Flow

```text
User Question
      │
      ▼
FastAPI Endpoint
      │
      ▼
LangGraph Workflow
      │
      ▼
Question Rewriter
      │
      ▼
Hybrid Retriever
      │
      ▼
Context Evaluation
      │
      ▼
Prompt Builder
      │
      ▼
Google Gemini
      │
      ▼
Response
      │
      ▼
Conversation Memory
      │
      ▼
LangSmith Trace
```

---

# 📊 Core Components

| Component | Purpose |
|----------|---------|
| FastAPI | REST API backend |
| Streamlit | User interface |
| LangGraph | Workflow orchestration |
| Gemini | LLM for response generation |
| ChromaDB | Vector similarity search |
| BM25 | Keyword-based retrieval |
| LangSmith | Workflow tracing & observability |
| RAGAS | RAG evaluation |
| Report Generator | JSON, CSV & HTML reports |
| Docker | Containerized deployment |


---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/AI-Knowledge-Operations-Platform.git

cd AI-Knowledge-Operations-Platform
```

---

## 2. Create a Virtual Environment

### Windows

```powershell
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file from `.env.example`.

Example:

```env
GOOGLE_API_KEY=YOUR_API_KEY

LANGCHAIN_API_KEY=YOUR_LANGSMITH_KEY

LANGCHAIN_TRACING_V2=true

LANGCHAIN_PROJECT=AI-Knowledge-Operations-Platform

LLM_MODEL=gemini-2.5-flash

EMBEDDING_MODEL=text-embedding-004
```

---

## 5. Run the Backend

```bash
python -m uvicorn src.main:app --reload
```

FastAPI:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

---

## 6. Run the Streamlit Frontend

```bash
streamlit run frontend/app.py
```

---

# 🐳 Docker Deployment

Build the image:

```bash
docker compose build
```

Run:

```bash
docker compose up
```

The application will be available at:

```
http://localhost:8000
```

---

# 📡 REST API

## Upload Documents

```
POST /api/v1/documents/upload
```

Uploads PDF documents into the knowledge base.

---

## Chat

```
POST /api/v1/chat
```

Generates answers using Hybrid RAG.

---

## Single Evaluation

```
POST /api/v1/evaluation/run
```

Runs RAGAS evaluation for one query.

---

## Batch Evaluation

```
POST /api/v1/evaluation/batch/run
```

Evaluates an entire benchmark dataset and generates reports.

---

# 📊 Evaluation Reports

Each evaluation automatically generates:

- JSON Report
- CSV Report
- HTML Report

Reports are stored inside:

```
reports/
```

Each report includes:

- Question
- Generated Answer
- Retrieved Context
- Sources
- Evaluation Scores
- Timestamp

---


# 🚀 Future Improvements

The following enhancements are planned:

- Authentication & User Management
- Multi-user conversations
- PostgreSQL support
- Redis caching
- Async document processing
- Kubernetes deployment
- CI/CD pipeline with GitHub Actions
- Real-time monitoring dashboard
- Elasticsearch integration
- Multi-modal document support
- Image understanding
- Voice interaction
- Model benchmarking
- Automatic prompt optimization

---

# 🏆 Key Engineering Highlights

This project demonstrates practical AI engineering skills including:

- Production-ready FastAPI architecture
- Modular service-oriented backend design
- Hybrid Retrieval (Vector Search + BM25)
- LangGraph workflow orchestration
- Google Gemini integration
- Retrieval-Augmented Generation (RAG)
- Conversation memory
- AI observability using LangSmith
- Automated RAG evaluation using RAGAS
- Report generation (JSON, CSV, HTML)
- Dockerized deployment
- REST API design
- Error handling & structured logging

---

# 📚 Skills Demonstrated

### AI / LLM

- Prompt Engineering
- Retrieval-Augmented Generation (RAG)
- LangGraph
- LangChain
- Gemini API
- Embedding Models
- Vector Search
- BM25
- AI Evaluation
- LLM Observability

### Backend

- FastAPI
- Python
- REST APIs
- Dependency Injection
- Modular Architecture

### Data

- ChromaDB
- Document Processing
- PDF Parsing

### DevOps

- Docker
- Docker Compose
- Environment Configuration
- Logging

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sri Sai Dileep**

AI Engineer | Generative AI | Agentic AI | LLM Engineering | FastAPI | LangGraph | RAG | Gemini