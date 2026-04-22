from pypdf import PdfReader


def load_pdf(file_path: str):
    documents = []
    reader = PdfReader(file_path)

    for i, page in enumerate(reader.pages):
        text = page.extract_text()

        if text:
            documents.append({
                "id": f"{file_path}_page_{i}",
                "text": text,
                "source": file_path,
                "page": i + 1
            })

    return documents