from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from services.embeddings import get_embeddings
from services.vector_store import get_retriever
from dotenv import load_dotenv
import os

load_dotenv()

MODEL_NAME = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

def _get_llm():
    return ChatGroq(
        model=MODEL_NAME,
        temperature=0.3,
    )

SUMMARY_PROMPT = PromptTemplate(
    input_variables=["context"],
    template="""You are a document summarization assistant. Based on the following document content, provide a concise summary.

Your summary should:
- Be concise and well-structured
- Use bullet points for key insights
- Highlight the most important information
- Be easy to read

Document content:
{context}

Summary:""",
)

QA_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a helpful assistant that answers questions about a PDF document. Use only the provided context to answer the question. If the context does not contain enough information, say so honestly.

Context:
{context}

Question: {question}

Answer:""",
)


def get_summary():
    """Generate a summary of the uploaded PDF using retrieved chunks."""
    embeddings = get_embeddings()
    retriever = get_retriever(embeddings, k=8)
    if retriever is None:
        return None

    docs = retriever.invoke("Summarize the main topics and key points of this document")
    context = "\n\n".join(doc.page_content for doc in docs)

    llm = _get_llm()
    response = llm.invoke(SUMMARY_PROMPT.format(context=context))
    return response.content


def answer_question(question: str):
    """Answer a question using RAG — retrieve relevant chunks then query the LLM."""
    embeddings = get_embeddings()
    retriever = get_retriever(embeddings, k=4)
    if retriever is None:
        return None

    docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in docs)

    llm = _get_llm()
    response = llm.invoke(QA_PROMPT.format(context=context, question=question))
    return response.content
