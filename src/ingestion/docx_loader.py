from docx import Document


def load_docx(file_path: str):
    documents = []
    doc = Document(file_path)

    full_text = []

    for para in doc.paragraphs:
        full_text.append(para.text)

    text = "\n".join(full_text)

    documents.append({
        "id": file_path,
        "text": text,
        "source": file_path,
        "page": None
    })

    return documents