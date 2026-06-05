# PDF RAG Chatbot

A simple, single-user PDF RAG (Retrieval-Augmented Generation) chatbot. Upload a PDF, get an automatic summary, and ask questions about it — all powered by local embeddings and Groq's LLM.

![Tech Stack](https://img.shields.io/badge/React-Vite-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-Python-green) ![LangChain](https://img.shields.io/badge/LangChain-RAG-orange)

---

## Features

- **Upload PDF** — Drag & drop or click to upload
- **Auto Summary** — Get a concise summary immediately after upload
- **RAG Chat** — Ask questions, get answers grounded in the PDF content
- **Local Embeddings** — Uses `sentence-transformers/all-MiniLM-L6-v2` (no API key needed)
- **FAISS** — Fast local vector search
- **Groq LLM** — Uses `llama-3.3-70b-versatile` via Groq API

---

## Project Structure

```
RAG-BOT/
├── backend/
│   ├── api/
│   │   ├── upload.py          # POST /upload
│   │   ├── summary.py         # POST /summary
│   │   └── chat.py            # POST /chat
│   ├── services/
│   │   ├── pdf_loader.py      # PDF loading + chunking
│   │   ├── embeddings.py      # HuggingFace embeddings
│   │   ├── vector_store.py    # FAISS store management
│   │   └── rag_chain.py       # LLM summary + Q&A
│   ├── uploads/               # Temporary PDF storage
│   ├── main.py                # FastAPI app entry
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── UploadZone.jsx
│   │   │   ├── SummaryCard.jsx
│   │   │   ├── ChatMessages.jsx
│   │   │   └── ChatInput.jsx
│   │   ├── App.jsx
│   │   ├── api.js
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
└── README.md
```

---

## Prerequisites

- **Python 3.10+**
- **Node.js 18+**
- **Groq API Key** (free at [console.groq.com/keys](https://console.groq.com/keys))

---

## Local Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd RAG-BOT
```

### 2. Backend setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux

# Add your Groq API key to .env
# GROQ_API_KEY=gsk_your_key_here

# Start the server
uvicorn main:app --reload
```

Backend runs at `http://localhost:8000`

### 3. Frontend setup

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at `http://localhost:5173`

---

## API Endpoints

| Method | Endpoint   | Description                    |
| ------ | ---------- | ------------------------------ |
| POST   | `/upload`  | Upload a PDF file              |
| POST   | `/summary` | Generate summary of loaded PDF |
| POST   | `/chat`    | Ask a question about the PDF   |

### POST /upload

**Request:** `multipart/form-data` with `file` field

**Response:**
```json
{
  "status": "success",
  "filename": "document.pdf",
  "pages": 12,
  "chunks": 45
}
```

### POST /summary

**Response:**
```json
{
  "summary": "• Key point 1\n• Key point 2\n..."
}
```

### POST /chat

**Request:**
```json
{ "message": "What is the main topic?" }
```

**Response:**
```json
{ "answer": "The document discusses..." }
```

---

## Environment Variables

| Variable      | Required | Default                    | Description          |
| ------------- | -------- | -------------------------- | -------------------- |
| `GROQ_API_KEY`| ✅ Yes   | —                          | Your Groq API key    |
| `GROQ_MODEL`  | ❌ No    | `llama-3.3-70b-versatile`  | LLM model to use     |

**API keys required: 1** (Groq only — embeddings are local)

---

## Dependencies

### Backend (Python)

| Package               | Purpose                     |
| --------------------- | --------------------------- |
| fastapi               | Web framework               |
| uvicorn               | ASGI server                 |
| python-multipart      | File upload support         |
| python-dotenv         | Environment variables       |
| langchain             | RAG orchestration           |
| langchain-groq        | Groq LLM integration        |
| langchain-huggingface | HuggingFace embeddings      |
| langchain-community   | FAISS vector store          |
| pypdf                 | PDF text extraction          |
| faiss-cpu             | Vector similarity search    |
| sentence-transformers | Local embedding model       |

### Frontend (JavaScript)

| Package               | Purpose                     |
| --------------------- | --------------------------- |
| react                 | UI library                  |
| react-dom             | React DOM renderer          |
| vite                  | Build tool / dev server     |
| @vitejs/plugin-react  | React support for Vite      |

---

## Deployment

### Backend on Render

1. Create a new **Web Service** on [render.com](https://render.com)
2. Connect your GitHub repo
3. Set:
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Add environment variable: `GROQ_API_KEY`

### Frontend on Vercel

1. Import project on [vercel.com](https://vercel.com)
2. Set **Root Directory** to `frontend`
3. Set **Framework Preset** to `Vite`
4. Update `src/api.js` to set `API_BASE` to your Render backend URL
5. Deploy

---

## License

MIT
