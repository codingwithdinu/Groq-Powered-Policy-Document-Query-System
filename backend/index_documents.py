from app.services.indexer import index_all_documents

if __name__ == "__main__":
    total = index_all_documents()
    print(f"[✓] Indexing complete. {total} chunks indexed.")
