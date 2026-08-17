from rag.document_processor import process_document


file_path = "data/company_overview.txt"

chunks = process_document(file_path)

print("Document processed successfully!")

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print("\n--- Chunk", i + 1, "---")
    print(chunk)