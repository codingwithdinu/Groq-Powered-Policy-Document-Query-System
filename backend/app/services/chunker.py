def chunk_text(text, chunk_size=500, overlap=50):
    """Split text into overlapping word-based chunks."""
    if not text or not text.strip():
        return []

    words = text.split()
    if len(words) <= chunk_size:
        return [text.strip()]

    step = chunk_size - overlap
    if step <= 0:
        step = chunk_size

    chunks = []
    for i in range(0, len(words), step):
        chunk = " ".join(words[i : i + chunk_size]).strip()
        if chunk:
            chunks.append(chunk)
    return chunks
