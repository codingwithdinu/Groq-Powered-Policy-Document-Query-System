import os

from app.config import UPLOAD_DIR
from app.services import parser, chunker, embedder, retriever

SUPPORTED_EXTENSIONS = (".pdf", ".docx", ".txt")


def index_all_documents(upload_dir=UPLOAD_DIR):
    """Extract, chunk, embed, and index every document in the upload directory."""
    if not os.path.isdir(upload_dir):
        return 0

    all_chunks = []
    all_metadatas = []

    for filename in sorted(os.listdir(upload_dir)):
        if not filename.lower().endswith(SUPPORTED_EXTENSIONS):
            continue

        file_path = os.path.join(upload_dir, filename)
        text = parser.extract_text(file_path)
        if not text or text.startswith("[Error"):
            continue

        chunks = chunker.chunk_text(text)
        all_chunks.extend(chunks)
        all_metadatas.extend(
            {"source": filename, "chunk_index": i, "text": chunk}
            for i, chunk in enumerate(chunks)
        )

    if not all_chunks:
        return 0

    embeddings = embedder.embed_chunks(all_chunks)
    retriever.save_to_faiss(embeddings, all_metadatas)
    return len(all_chunks)
