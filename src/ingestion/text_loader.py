def load_txt(file_path: str):
    documents = []

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    documents.append({
        "id": file_path,
        "text": text,
        "source": file_path,
        "page": None
    })

    return documents