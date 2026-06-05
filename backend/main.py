from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.upload import router as upload_router
from api.summary import router as summary_router
from api.chat import router as chat_router
import os

app = FastAPI(title="PDF RAG Chatbot", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(summary_router)
app.include_router(chat_router)

os.makedirs("uploads", exist_ok=True)

@app.get("/")
def root():
    return {"message": "PDF RAG Chatbot API is running"}
