# 🛡️ PolicyPilot — Groq-Powered Policy Document Query System (RAG)

A full-stack **Retrieval-Augmented Generation (RAG)** application that lets users
upload insurance policy documents (PDF / DOCX / TXT) and ask natural-language
questions about coverage, waiting periods, exclusions, and claim eligibility —
with instant, clause-backed answers powered by **Groq** and **FAISS**.

The project is split into two independent parts:

- **`backend/`** — a pure FastAPI REST API (no UI).
- **`frontend/`** — a standalone static website (HTML/CSS/JS) that talks to the API.

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app (API only, CORS enabled)
│   ├── config.py            # Config + absolute paths + env loading
│   ├── routes/
│   │   ├── query.py         # POST /api/query
│   │   └── uploads.py       # POST /api/upload (validates + indexes)
│   └── services/
│       ├── parser.py        # PDF/DOCX/TXT text extraction
│       ├── chunker.py       # Overlapping text chunking
│       ├── embedder.py      # Sentence-transformers embeddings
│       ├── retriever.py     # FAISS vector search
│       ├── llm_reasoner.py  # Groq chat + prompts
│       └── indexer.py       # End-to-end document indexing
├── prompts/                 # Prompt templates
├── data/uploads/            # Uploaded documents
├── vector_store/faiss_index/ # FAISS index + metadata
├── run.py                   # Dev server launcher
├── index_documents.py       # CLI: re-index all documents
├── requirements.txt
└── .env                     # API keys (git-ignored)

frontend/
├── index.html               # Chat + upload UI
├── about.html / services.html / contact.html
├── style.css                # Modern responsive styling
└── script.js                # API calls + chat logic
```

---

## 🚀 Getting Started

### 1. Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt

# (optional) index existing documents
python index_documents.py

# start the API server
python run.py
# → http://localhost:8000
```

Health check: `http://localhost:8000/api/health`

### 2. Frontend (static site)

The frontend is fully standalone. Serve it with any static server:

```bash
cd frontend
python -m http.server 3000
# → http://localhost:3000
```

Or open `frontend/index.html` directly in a browser (or use the VS Code
"Live Server" extension).

> By default the frontend calls `http://localhost:8000/api`. To point it at a
> different backend, set `window.API_BASE` before `script.js` loads, or edit the
> `API_BASE` constant at the top of `frontend/script.js`.

---

## 🔌 API Endpoints

| Method | Endpoint        | Description                                  |
| ------ | --------------- | -------------------------------------------- |
| GET    | `/api/health`   | Health check                                 |
| POST   | `/api/upload`   | Upload a PDF/DOCX/TXT and rebuild the index  |
| POST   | `/api/query`    | Ask a question, get a clause-backed answer   |

**Query example:**

```bash
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Is knee surgery covered after 6 months?"}'
```

---

## ⚙️ Configuration (`backend/.env`)

```
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

---

## 🛠️ What was fixed / improved

- **Separated backend & frontend** — the API no longer serves HTML; the frontend
  is a standalone static site that calls the API over CORS.
- **Fixed the retrieval bug** — the query endpoint was embedding the LLM's parsed
  JSON instead of the user's actual question; it now embeds the real query.
- **Fixed fragile paths** — prompts, uploads, and the FAISS index now use absolute
  paths derived from the backend directory, so the app works from any cwd.
- **Fixed deprecated model** — replaced `llama3-8b-8192` with
  `llama-3.3-70b-versatile` (configurable).
- **Fixed env loading** — `GROQ_API_KEY` is now read once via `config.py`.
- **Added upload validation & auto-indexing** — uploads are validated by extension
  and the FAISS index is rebuilt automatically.
- **Added error handling** — Groq API failures, missing index, and empty queries
  are handled gracefully.
- **Modern UI/UX** — responsive chat interface, drag-and-drop upload, typing
  indicator, source-clause citations, gradient hero, and mobile navigation.
