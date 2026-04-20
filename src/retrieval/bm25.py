from rank_bm25 import BM25Plus
from typing import List, Dict
import re

STOPWORDS = {"what", "is", "the", "a", "an", "of", "in", "for"}


def tokenize(text):
    # Handle list → string
    if isinstance(text, list):
        text = " ".join(text)

    text = text.lower()

    # Keep alphanumeric tokens like "bm25"
    tokens = re.findall(r"[a-z0-9]+", text)

    return [t for t in tokens if t not in STOPWORDS]


class BM25Retriever:
    def __init__(self, documents: List[Dict]):
        self.documents = documents

        # Ensure all text is string
        self.texts = [
            doc["text"] if isinstance(doc["text"], str)
            else " ".join(doc["text"])
            for doc in documents
        ]

        # Tokenize documents
        self.tokenized_texts = [tokenize(text) for text in self.texts]

        # DEBUG (optional)
        print("\n[DEBUG] Tokenized Documents:")
        for i, t in enumerate(self.tokenized_texts):
            print(f"Doc {i}: {t}")

        # ✅ FIX: Use BM25Plus instead of BM25Okapi
        self.bm25 = BM25Plus(self.tokenized_texts)

    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        tokenized_query = tokenize(query)

        print("\n[DEBUG] Query tokens:", tokenized_query)

        scores = self.bm25.get_scores(tokenized_query)

        print("[DEBUG] Raw scores:", scores)

        # Normalize scores
        max_score = max(scores) if max(scores) > 0 else 1
        norm_scores = [s / max_score for s in scores]

        top_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )[:top_k]

        results = []
        for i in top_indices:
            results.append({
                "document": self.documents[i],
                "score": float(norm_scores[i])
            })

        return results