import json
import os


def load_all_chunks(folder="data/chunks"):
    all_chunks = []

    if not os.path.exists(folder):
        return []

    for file in os.listdir(folder):
        if file.endswith(".json"):
            with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
                all_chunks.extend(json.load(f))

    return all_chunks
