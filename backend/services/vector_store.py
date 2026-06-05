from langchain_community.vectorstores import FAISS

FAISS_INDEX_DIR = "faiss_index"

_vector_store = None

def store_vectors(chunks, embeddings):
    """Create a FAISS vector store from document chunks and persist it."""
    global _vector_store
    _vector_store = FAISS.from_documents(chunks, embeddings)
    _vector_store.save_local(FAISS_INDEX_DIR)
    return _vector_store

def load_vectors(embeddings):
    """Load an existing FAISS index from disk."""
    global _vector_store
    if _vector_store is None:
        try:
            _vector_store = FAISS.load_local(
                FAISS_INDEX_DIR,
                embeddings,
                allow_dangerous_deserialization=True,
            )
        except Exception:
            return None
    return _vector_store

def get_retriever(embeddings, k: int = 4):
    """Return a retriever from the in-memory or loaded FAISS store."""
    store = load_vectors(embeddings)
    if store is None:
        return None
    return store.as_retriever(search_kwargs={"k": k})
