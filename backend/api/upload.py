from fastapi import APIRouter, UploadFile, File, HTTPException
from services.pdf_loader import load_pdf
from services.embeddings import get_embeddings
from services.vector_store import store_vectors
import os
import shutil

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")

    # Clear old uploads
    shutil.rmtree(UPLOAD_DIR, ignore_errors=True)
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Load and split PDF
    print(f"Loading PDF from {file_path}...")
    chunks = load_pdf(file_path)
    print(f"Split into {len(chunks)} chunks.")

    # Generate embeddings and store in FAISS
    print("Initializing embeddings/vector store...")
    embeddings = get_embeddings()
    store_vectors(chunks, embeddings)
    print("Storage complete.")

    return {
        "status": "success",
        "filename": file.filename,
        "pages": len(set(c.metadata.get("page", 0) for c in chunks)),
        "chunks": len(chunks),
    }
