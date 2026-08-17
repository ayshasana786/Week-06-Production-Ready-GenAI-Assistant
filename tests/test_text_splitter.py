from rag.document_loader import load_text_file
from rag.text_splitter import split_text


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

chunks = split_text(text)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print("\n--- Chunk", i + 1, "---")
    print(chunk)