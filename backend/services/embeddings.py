from langchain_huggingface import HuggingFaceEmbeddings

_embeddings = None

def get_embeddings():
    """Return a singleton HuggingFace embeddings instance."""
    global _embeddings
    if _embeddings is None:
        print("Downloading/Loading HuggingFace embeddings (this may take a minute on first run)...")
        _embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        print("Embeddings loaded successfully.")
    return _embeddings
