from src.ingestion.loader import Load_documents
docs =Load_documents('data/document.json')

print(f"test-1:Loaded {len(docs)} documents.")

for doc in docs:
    print(doc["text"])


print(f"test-2 :chunking documents...")
from src.processing.chunker import chunk_documents
chunks = chunk_documents(docs,chunk_size=100,overlap=20)
for chunk in chunks:
    print(f"Document ID: {chunk['id']}")
    for text in chunk['text']:
        print(f"Chunk: {text}")



