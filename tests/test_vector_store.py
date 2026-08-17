from rag.document_loader import load_text_file
from rag.text_splitter import split_text
from rag.vector_store import create_vector_store


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

chunks = split_text(text)

vector_store = create_vector_store(chunks)

print("FAISS vector store created successfully!")

results = vector_store.similarity_search(
    "What is DStarix AI Assistant?",
    k=1
)

print("\nSearch Result:")
print(results[0].page_content)