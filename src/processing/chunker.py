from typing import List, Dict
import json
import os


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 20):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = words[i:i + chunk_size]
        chunks.append(" ".join(chunk))

    return chunks


def get_base_filename(path: str) -> str:
    return os.path.splitext(os.path.basename(path))[0]


def chunk_documents(
    documents: List[Dict],
    chunk_size: int = 100,
    overlap: int = 20,
    save_dir: str = "data/chunks"
) -> List[Dict]:

    os.makedirs(save_dir, exist_ok=True)
    all_chunks = []

    grouped_docs = {}
    for doc in documents:
        source = doc.get("source", "unknown")
        grouped_docs.setdefault(source, []).append(doc)

    for source, docs in grouped_docs.items():
        file_chunks = []
        base_name = get_base_filename(source)
        save_path = os.path.join(save_dir, f"{base_name}.json")

        for doc in docs:
            text_chunks = chunk_text(doc["text"], chunk_size, overlap)

            for i, chunk in enumerate(text_chunks):
                chunked_doc = {
                    **doc,
                    "id": f"{doc.get('id', '')}_{i}",
                    "text": chunk,
                    "file_name": base_name
                }
                file_chunks.append(chunked_doc)

        with open(save_path, "w", encoding="utf-8") as f:
            json.dump(file_chunks, f, indent=2, ensure_ascii=False)

        print(f"✅ {source} → {save_path} ({len(file_chunks)} chunks)")
        all_chunks.extend(file_chunks)

    return all_chunks