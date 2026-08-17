from rag.document_loader import load_text_file


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

print(text)