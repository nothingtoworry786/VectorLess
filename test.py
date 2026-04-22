import os
from src.ingestion.pdf_loader import load_pdf
from src.processing.chunker import chunk_documents
from src.utils.load_chunks import load_all_chunks
from src.retrieval.bm25 import BM25Retriever


DATA_FILE = "data/Head_First_Design_Patterns.pdf"  # 🔥 change this


def main():
    # Step 1: Check if chunks exist
    if not os.path.exists("data/chunks"):
        print("⚡ Chunking documents...")
        docs = load_pdf(DATA_FILE)
        chunk_documents(docs)
    else:
        print("✅ Using existing chunks")

    # Step 2: Load chunks
    documents = load_all_chunks()
    print(f"Loaded {len(documents)} chunks")

    # Step 3: Search
    retriever = BM25Retriever(documents)

    while True:
        query = input("\n🔍 Ask something (or 'exit'): ")
        if query.lower() == "exit":
            break

        results = retriever.search(query)

        for i, doc in enumerate(results):
            print(f"\nResult {i+1}")
            print(f"📄 {doc.get('file_name')} (Page {doc.get('page')})")
            print(f"Score: {doc['score']:.2f}")
            print(doc["text"][:300], "...")


if __name__ == "__main__":
    main()
