from pathlib import Path
from pypdf import PdfReader

from rag.text_splitter import split_text


def process_document(file_path):

    path = Path(file_path)

    if path.suffix.lower() == ".txt":

        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

    elif path.suffix.lower() == ".pdf":

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text = text + page_text + "\n"

    else:
        raise ValueError("Only PDF and TXT files are supported.")

    chunks = split_text(text)

    return chunks