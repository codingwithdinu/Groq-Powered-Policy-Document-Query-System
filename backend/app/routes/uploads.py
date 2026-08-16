import os

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.config import UPLOAD_DIR
from app.services import indexer

router = APIRouter()

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename or ""
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext or '(none)'}'. Allowed: .pdf, .docx, .txt",
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    safe_name = os.path.basename(filename)
    file_path = os.path.join(UPLOAD_DIR, safe_name)

    content = await file.read()
    with open(file_path, "wb") as buffer:
        buffer.write(content)

    # Rebuild the FAISS index so the new document is immediately searchable.
    num_chunks = indexer.index_all_documents()

    return {
        "message": f"Uploaded '{safe_name}' and indexed {num_chunks} chunks.",
        "filename": safe_name,
        "chunks_indexed": num_chunks,
    }
