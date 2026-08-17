from rag.document_loader import load_text_file
from rag.text_splitter import split_text
from rag.vector_store import create_vector_store
from rag.retriever import create_retriever


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

chunks = split_text(text)

vector_store = create_vector_store(chunks)

retriever = create_retriever(vector_store)

question = "What is DStarix AI Assistant?"

results = retriever.invoke(question)

print("Number of documents retrieved:", len(results))

print("\nRetrieved Documents:")

for document in results:
    print("\n---")
    print(document.page_content)