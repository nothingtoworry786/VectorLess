from typing import List, Dict
from src.retrieval.bm25 import BM25Retriever
from src.generation.llm import generate_answer


def build_context(docs: List[Dict]) -> str:
    """
    Combine retrieved documents into a single context string.
    """
    context = "\n\n".join([doc["text"] for doc in docs])
    return context


def run_rag(query: str, retriever: BM25Retriever, top_k: int = 3) -> str:
    """
    Run full RAG pipeline.

    Args:
        query (str): User query
        retriever (BM25Retriever): BM25 retriever
        top_k (int): Number of docs to retrieve

    Returns:
        str: Final generated answer
    """

    # 1. Retrieve documents
    retrieved_docs = retriever.search(query, top_k=top_k)

    # 2. Build context
    context = build_context(retrieved_docs)

    # 3. Generate answer
    answer = generate_answer(context, query)

    return answer