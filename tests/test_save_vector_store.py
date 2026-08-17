from rag.document_loader import load_text_file
from rag.text_splitter import split_text
from rag.vector_store import create_vector_store, save_vector_store


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

chunks = split_text(text)

vector_store = create_vector_store(chunks)

save_vector_store(vector_store)

print("Vector store test completed successfully!")