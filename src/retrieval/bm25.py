from rank_bm25 import BM25Okapi


class BM25Retriever:
    def __init__(self, documents):
        self.documents = documents
        self.corpus = [doc["text"].split() for doc in documents]
        self.bm25 = BM25Okapi(self.corpus)

    def search(self, query, top_k=5):
        query_tokens = query.split()
        scores = self.bm25.get_scores(query_tokens)

        ranked = sorted(
            zip(self.documents, scores),
            key=lambda x: x[1],
            reverse=True
        )

        results = []
        for doc, score in ranked[:top_k]:
            results.append({
                **doc,
                "score": score
            })

        return results