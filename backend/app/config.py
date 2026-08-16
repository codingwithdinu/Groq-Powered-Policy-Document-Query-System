import os
from pathlib import Path

from dotenv import load_dotenv

# Absolute path to the backend directory (parent of this "app" package).
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from backend/.env
load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

# Absolute paths so the app works regardless of the current working directory.
VECTOR_INDEX_PATH = str(BASE_DIR / "vector_store" / "faiss_index" / "index")
UPLOAD_DIR = str(BASE_DIR / "data" / "uploads")
CHUNK_DIR = str(BASE_DIR / "data" / "processed")
PROMPTS_DIR = str(BASE_DIR / "prompts")
