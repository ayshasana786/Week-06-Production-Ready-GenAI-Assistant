# DStarix AI Assistant

A production-ready Generative AI assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from company documents.

## Project Overview

DStarix AI Assistant allows users to upload PDF or TXT documents and ask questions about their content.

The application processes the documents, splits the text into chunks, creates embeddings, stores them in a FAISS vector database, retrieves relevant information, and uses Google Gemini to generate the final answer.

## Technologies Used

- Python
- FastAPI
- LangChain
- Google Gemini
- FAISS
- RAG
- Embeddings
- Pydantic

## Features

- Upload PDF and TXT documents
- Document processing
- Text chunking
- Text embeddings
- FAISS vector search
- Document retrieval
- Gemini-powered question answering
- FastAPI REST API
- Health check endpoint
- Swagger API documentation

## Project Structure

```text
Week-06-Production-Ready-GenAI-Assistant/
│
├── data/
│   ├── company_overview.txt
│   └── product_information.txt
│
├── rag/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── document_processor.py
│   ├── embeddings.py
│   ├── rag_chain.py
│   ├── retriever.py
│   ├── text_splitter.py
│   └── vector_store.py
│
├── tests/
│   ├── test_document_loader.py
│   ├── test_document_processor.py
│   ├── test_embeddings.py
│   ├── test_rag_chain.py
│   ├── test_retriever.py
│   ├── test_save_vector_store.py
│   ├── test_text_splitter.py
│   └── test_vector_store.py
│
├── app.py
├── requirements.txt
└── .gitignore
