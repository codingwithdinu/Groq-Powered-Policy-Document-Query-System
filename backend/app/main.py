from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import query, uploads

app = FastAPI(
    title="Policy Document Query API",
    description="RAG-powered insurance policy question answering (Groq + FAISS).",
    version="1.0.0",
)

# CORS — allow the standalone frontend (and any dev server) to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(query.router, prefix="/api", tags=["query"])
app.include_router(uploads.router, prefix="/api", tags=["uploads"])


@app.get("/api/health", tags=["health"])
def health():
    return {"status": "ok", "service": "policy-document-query-api"}
