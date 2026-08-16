# 🛡️ PolicyPilot — Groq-Powered Policy Document Query System (RAG)

> **Upload your insurance policy PDF → ask questions in plain English → get instant, clause-backed answers.**

PolicyPilot is a smart assistant that helps you understand long, confusing insurance
policy documents. Instead of reading 40+ pages of legal jargon, you upload the
document and ask questions like *"Is knee surgery covered after 6 months?"* — and
get a clear answer backed by the exact policy clause.

---

## ✨ What is RAG? (explained simply)

This project uses **Retrieval-Augmented Generation (RAG)**, a technique that makes
AI answers *accurate and grounded* instead of made-up.

A normal AI (LLM) answers from its training data and can **hallucinate** (make
things up). RAG fixes this in two steps:

1. **Retrieval** — first, find the most relevant pieces of *your* document.
2. **Generation** — then, ask the AI to answer *using only those pieces*.

So every answer is backed by a real clause from your actual policy — not guesswork.

---

## 🧠 How it works (the flow)

### 📥 Flow 1 — Upload & index a document

```
User uploads PDF / DOCX / TXT
   → POST /api/upload
   → file saved to backend/data/uploads/
   → text extracted            (parser.py)
   → text split into ~500-word chunks  (chunker.py)
   → chunks converted to vectors       (embedder.py — all-MiniLM-L6-v2)
   → vectors stored in a FAISS index   (retriever.py)
```

### 💬 Flow 2 — Ask a question

```
User types a question
   → POST /api/query
   → question converted to a vector
   → FAISS finds the top-5 most similar chunks
   → chunks + question sent to Groq LLM (llama-3.3-70b-versatile)
   → LLM answers using ONLY those chunks
   → answer + source clauses shown in the UI
```

---

## 🚀 Features

- 📄 Upload insurance policies (PDF, DOCX, TXT)
- 💬 Ask questions in natural language
- 🎯 Clause-backed answers with source citations
- ⚡ Fast vector search using FAISS
- 🧠 Powered by the Groq LLM
- 🎨 Modern, responsive chat UI
- 📱 Mobile-friendly

---

## 🛠️ Tech Stack

| Layer       | Technology                              |
| ----------- | --------------------------------------- |
| Backend     | Python, FastAPI                         |
| LLM         | Groq (`llama-3.3-70b-versatile`)        |
| Embeddings  | sentence-transformers (`all-MiniLM-L6-v2`) |
| Vector DB   | FAISS                                   |
| Frontend    | HTML, CSS, JavaScript (vanilla)         |

---

## 📁 Project Structure

```
Groq-Powered-Policy-Document-Query-System/
├── backend/                        # FastAPI API (no UI)
│   ├── app/
│   │   ├── main.py                 # App entry — registers routes + CORS
│   │   ├── config.py               # Loads .env, defines absolute paths
│   │   ├── routes/
│   │   │   ├── query.py            # POST /api/query
│   │   │   └── uploads.py          # POST /api/upload
│   │   └── services/
│   │       ├── parser.py           # Extract text from PDF/DOCX/TXT
│   │       ├── chunker.py          # Split text into overlapping chunks
│   │       ├── embedder.py         # Text → vectors
│   │       ├── retriever.py        # FAISS similarity search
│   │       ├── llm_reasoner.py     # Groq chat + answer prompt
│   │       └── indexer.py          # Full indexing pipeline
│   ├── prompts/                    # Prompt templates
│   ├── data/uploads/               # Uploaded documents
│   ├── vector_store/faiss_index/   # FAISS index + metadata
│   ├── run.py                      # Start the API server
│   ├── index_documents.py          # CLI: re-index all documents
│   ├── requirements.txt
│   └── .env                        # Your API key (NOT committed)
│
└── frontend/                       # Static website
    ├── index.html                  # Chat + upload UI
    ├── about.html / services.html / contact.html
    ├── style.css                   # Styling
    └── script.js                   # Calls the backend API
```

---

## ✅ Prerequisites

- **Python 3.10+** (tested on 3.12)
- A **Groq API key** — free at [console.groq.com](https://console.groq.com)
- Git (optional)

---

## 🚀 Getting Started (step by step)

### Step 1 — Clone the repository

```bash
git clone https://github.com/codingwithdinu/Groq-Powered-Policy-Document-Query-System.git
cd Groq-Powered-Policy-Document-Query-System
```

### Step 2 — Set up the backend

```bash
cd backend

# 1. Install dependencies
pip install -r requirements.txt
```

Create a file named `.env` inside the `backend/` folder:

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

> 🔑 Replace `your_groq_api_key_here` with your real key from
> [console.groq.com](https://console.groq.com).

```bash
# 2. (Optional) index documents already present in data/uploads/
python index_documents.py

# 3. Start the API server
python run.py
```

✅ Backend is now running at **http://localhost:8000**

Check it works: open http://localhost:8000/api/health → you should see
`{"status":"ok","service":"policy-document-query-api"}`.

### Step 3 — Run the frontend

Open a **second terminal**:

```bash
cd frontend
python -m http.server 3000
```

✅ Frontend is now running at **http://localhost:3000**

> You can also open `frontend/index.html` directly in a browser, or use the
> VS Code **"Live Server"** extension.

### Step 4 — Use it!

1. Open **http://localhost:3000**
2. Drag & drop a policy PDF into the upload box → click **Upload & Index**
3. Ask a question, e.g. *"What is the waiting period for surgery?"*
4. Read the answer, and expand **"📎 Source clauses"** to see the evidence.

---

## 🔌 API Reference

| Method | Endpoint      | Description                                    |
| ------ | ------------- | ---------------------------------------------- |
| GET    | `/api/health` | Health check                                   |
| POST   | `/api/upload` | Upload a document (multipart form, field `file`) |
| POST   | `/api/query`  | Ask a question (JSON body `{"query": "..."}`)  |

**Example — ask a question:**

```bash
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Is knee surgery covered after 6 months?"}'
```

**Example — upload a document:**

```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@/path/to/policy.pdf"
```

---

## 🔧 Connecting frontend ↔ backend

The frontend calls the backend using the `API_BASE` constant at the top of
`frontend/script.js`:

```js
const API_BASE = window.API_BASE || "http://localhost:8000/api";
```

If your backend runs on a different host/port, change this value. CORS is already
enabled on the backend, so any origin can call it.

---

## 🧯 Troubleshooting

| Problem | Fix |
| ------- | --- |
| `Error contacting Groq: 401 Invalid API Key` | Your key is wrong/expired. Get a new one from [console.groq.com](https://console.groq.com), update `backend/.env`, then **restart the server**. |
| `WinError 10013` (port already in use) | Another server is using port 8000. Stop it (Ctrl+C in its terminal) or change the port in `run.py`. |
| "No policy documents have been indexed yet" | No documents in the index. Upload a document or run `python index_documents.py`. |
| Frontend can't reach the backend | Check `API_BASE` in `script.js` matches your backend URL. |
| `ModuleNotFoundError: sentence_transformers` | Run `pip install -r requirements.txt` again. |

---

## ☁️ Deployment (Render)

The repo includes a `render.yaml` Blueprint so you can deploy both services in one
click.

1. Go to [render.com](https://render.com) → **New → Blueprint** → select this repo.
2. Render creates two services: **backend** (FastAPI) and **frontend** (static).
3. Set the `GROQ_API_KEY` environment variable when prompted.
4. After the backend is live, copy its URL (e.g.
   `https://policy-pilot-api.onrender.com`) and update `frontend/config.js`:

   ```js
   window.API_BASE = "https://policy-pilot-api.onrender.com/api";
   ```

5. Redeploy the frontend.

> **Note:** the embedding model (~90 MB) downloads on the first request, so the
> first answer can be slow. Uploaded documents and the FAISS index are stored on
> Render's ephemeral disk and are reset on redeploy.

---

## 📄 License & Credits

This project is for educational purposes. Sample policy documents belong to their
respective insurers.

Built with ❤️ using **Groq**, **FastAPI**, **FAISS**, and **sentence-transformers**.


