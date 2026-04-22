import json
from typing import List, Dict


def load_json(file_path: str) -> List[Dict]:

    documents = []

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    for i, item in enumerate(data):
        documents.append({
            "id": item.get("id", i),
            "text": item.get("text", ""),
            "source": item.get("source", file_path),
            "page": item.get("page", None),
            "tags": item.get("tags", [])
        })

    return documents