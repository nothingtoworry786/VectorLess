from src.ingestion.loader import Load_documents

# -------- TEST 1: Load documents --------
docs = Load_documents('data/document.json')

print(f"test-1: Loaded {len(docs)} documents.\n")

for doc in docs:
    print(doc["text"])


# -------- TEST 2: Chunking --------
print("\ntest-2: chunking documents...\n")

from src.processing.chunker import chunk_documents

chunks = chunk_documents(docs, chunk_size=100, overlap=20)

for chunk in chunks:
    print(f"Document ID: {chunk['id']}")

    if isinstance(chunk["text"], list):
        for text in chunk["text"]:
            print(f"Chunk: {text}")
    else:
        print(f"Chunk: {chunk['text']}")

    print("-" * 40)


# -------- TEST 3: BM25 Retrieval --------
print("\ntest-3: retrieving documents using BM25...\n")

from src.retrieval.bm25 import BM25Retriever

retriever = BM25Retriever(chunks)

query = "what is rag" 
results = retriever.search(query, top_k=3)

print(f"Top 3 results for query: '{query}'\n")

for result in results:
    doc = result["document"]

    print(f"Document ID: {doc['id']}")
    print(f"Source: {doc.get('source', 'N/A')}")
    print(f"Score: {result['score']:.4f}")

    if isinstance(doc["text"], list):
        for text in doc["text"]:
            print(f"Chunk: {text}")
    else:
        print(f"Chunk: {doc['text']}")

    print("-" * 40)