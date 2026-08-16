# ============================================================
# PolicyPilot Backend — FastAPI + Groq + FAISS (RAG)
# ============================================================

FROM python:3.12-slim

# Stream logs directly & skip .pyc files
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System packages required to build some Python wheels
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies (own layer for caching)
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Pre-download the embedding model so the first request is fast
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"

# Copy application code
COPY . .

# Create runtime directories
RUN mkdir -p data/uploads vector_store/faiss_index

EXPOSE 8000

# Use Render's $PORT when available, otherwise 8000 (local)
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
