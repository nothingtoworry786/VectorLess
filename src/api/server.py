from fastapi import FastAPI
from pydantic import BaseModel

from src.ingestion.loader import load_documents
from src.processing.chunker import chunk_documents
from src.retrieval.bm25 import BM25Retriever
from src.pipeline.rag_pipeline import run_rag


# Initialize app
app = FastAPI(title="Vectorless RAG API")


# Request schema
class QueryRequest(BaseModel):
    query: str


# Load system once (important)
docs = load_documents("data/documents.json")
chunks = chunk_documents(docs)
retriever = BM25Retriever(chunks)


@app.get("/")
def home():
    return {"message": "Vectorless RAG API is running 🚀"}


@app.post("/ask")
def ask_question(request: QueryRequest):
    answer = run_rag(request.query, retriever)
    return {
        "query": request.query,
        "answer": answer
    }