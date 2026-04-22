import os

from src.ingestion.pdf_loader import load_pdf
from src.ingestion.text_loader import load_txt
from src.ingestion.docx_loader import load_docx
from src.ingestion.json_loader import load_json   # ✅ NEW


def load_documents(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return load_pdf(file_path)

    elif ext == ".txt":
        return load_txt(file_path)

    elif ext == ".docx":
        return load_docx(file_path)

    elif ext == ".json":
        return load_json(file_path)   # ✅ NEW

    else:
        raise ValueError(f"Unsupported file type: {ext}")