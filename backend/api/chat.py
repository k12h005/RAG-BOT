from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.rag_chain import answer_question

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    answer = answer_question(request.message)
    if answer is None:
        raise HTTPException(status_code=400, detail="No PDF uploaded yet.")
    return {"answer": answer}
