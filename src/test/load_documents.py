# -------- TEST 1: Load documents --------
from src.ingestion.loader import load_documents

docs = load_documents('data/document.json')

# Normalize text (ensure all are strings)
for doc in docs:
    if isinstance(doc.get("text"), list):
        doc["text"] = " ".join(doc["text"])

print(f"test-1: Loaded {len(docs)} documents.\n")

for doc in docs:
    print(doc["text"])


# -------- TEST 2: Chunking -------- 
print("\ntest-2: chunking documents...\n")

from src.processing.chunker import chunk_documents

chunks = chunk_documents(docs, chunk_size=100, overlap=20)

# Ensure chunk structure consistency
normalized_chunks = []
for i, chunk in enumerate(chunks):
    text = chunk["text"]

    if isinstance(text, list):
        text = " ".join(text)

    normalized_chunks.append({
        "id": chunk.get("id"),
        "chunk_id": i,
        "text": text,
        "source": chunk.get("source", "N/A")
    })

print(f"Total chunks created: {len(normalized_chunks)}\n")

for chunk in normalized_chunks[:5]:  # show only first 5
    print(f"Document ID: {chunk['id']}")
    print(f"Chunk ID: {chunk['chunk_id']}")
    print(f"Chunk: {chunk['text']}")
    print("-" * 40)


# -------- TEST 3: BM25 Retrieval --------
print("\ntest-3: retrieving documents using BM25...\n")

from src.retrieval.bm25 import BM25Retriever

retriever = BM25Retriever(normalized_chunks)

query = "what is rag"
results = retriever.search(query, top_k=3)

print(f"Top 3 results for query: '{query}'\n")

for result in results:
    doc = result["document"]

    print(f"Document ID: {doc['id']}")
    print(f"Chunk ID: {doc.get('chunk_id')}")
    print(f"Source: {doc.get('source', 'N/A')}")
    print(f"Score: {result['score']:.4f}")
    print(f"Chunk: {doc['text']}")
    print("-" * 40)


# -------- TEST 4: Generate Answer --------
print("\ntest-4: generating answer...\n")

from src.generation.llm import generate_answer

# Build clean context string for LLM
context_text = "\n\n".join([
    result["document"]["text"]
    for result in results
])

# 🔥 DEBUG: show context sent to LLM
print("\n[DEBUG] Context sent to LLM:\n")
print(context_text)
print("\n" + "="*60 + "\n")

query = "What is RAG?"

# 🔥 DEBUG: show query
print(f"[DEBUG] Query: {query}\n")

answer = generate_answer(context_text, query)

print("\nFinal Answer:\n")
print(answer)


# -------- TEST 5: FORCE REAL GENERATION --------
print("\n\ntest-5: forcing LLM to explain (better test)...\n")

complex_query = "Explain RAG in simple words"

print(f"[DEBUG] Query: {complex_query}\n")

complex_answer = generate_answer(context_text, complex_query)

print("Better Answer:\n")
print(complex_answer)


# -------- TEST 6: EDGE CASE --------
print("\n\ntest-6: unknown question...\n")

unknown_query = "What is quantum gravity?"

print(f"[DEBUG] Query: {unknown_query}\n")

unknown_answer = generate_answer(context_text, unknown_query)

print("Unknown Answer:\n")
print(unknown_answer)