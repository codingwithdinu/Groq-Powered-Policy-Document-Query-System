import json
import os

import faiss
import numpy as np

from app.config import VECTOR_INDEX_PATH


def save_to_faiss(embeddings, metadatas, index_path=VECTOR_INDEX_PATH):
    if not embeddings:
        raise ValueError("Cannot save an empty index (no embeddings provided).")
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)

    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    vectors = np.array(embeddings).astype("float32")
    index.add(vectors)

    faiss.write_index(index, index_path)
    with open(index_path + "_metadata.json", "w", encoding="utf-8") as f:
        json.dump(metadatas, f)


def load_faiss_index(index_path=VECTOR_INDEX_PATH):
    index = faiss.read_index(index_path)
    with open(index_path + "_metadata.json", "r", encoding="utf-8") as f:
        metadata = json.load(f)
    return index, metadata


def retrieve_chunks(query: str, top_k: int = 5):
    """Retrieve the most relevant policy chunks for a natural-language query."""
    if not os.path.exists(VECTOR_INDEX_PATH):
        return []

    from app.services import embedder

    index, metadata = load_faiss_index()
    if index.ntotal == 0:
        return []

    query_vec = np.array([embedder.embed_query(query)]).astype("float32")
    k = min(top_k, index.ntotal)
    _, indices = index.search(query_vec, k=k)

    chunks = []
    for i in indices[0]:
        if 0 <= i < len(metadata):
            chunks.append(metadata[i])
    return chunks
