from rag.document_loader import load_text_file
from rag.text_splitter import split_text
from rag.embeddings import create_embeddings


file_path = "data/company_overview.txt"

text = load_text_file(file_path)

chunks = split_text(text)

embeddings = create_embeddings()

vectors = embeddings.embed_documents(chunks)

print("Number of chunks:", len(chunks))

print("Number of vectors:", len(vectors))

print("Vector size:", len(vectors[0]))

print("First vector:")
print(vectors[0])