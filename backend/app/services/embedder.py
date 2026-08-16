from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def embed_chunks(chunks):
    if not chunks:
        return []
    return _get_model().encode(chunks).tolist()


def embed_query(text):
    return _get_model().encode([text])[0].tolist()
