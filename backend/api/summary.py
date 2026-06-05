from fastapi import APIRouter, HTTPException
from services.rag_chain import get_summary

router = APIRouter()

@router.post("/summary")
def generate_summary():
    summary = get_summary()
    if summary is None:
        raise HTTPException(status_code=400, detail="No PDF uploaded yet.")
    return {"summary": summary}
