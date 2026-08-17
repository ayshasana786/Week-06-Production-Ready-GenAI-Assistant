import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS

from rag.embeddings import create_embeddings
from rag.retriever import create_retriever


load_dotenv()


def load_vector_store():

    embeddings = create_embeddings()

    vector_store = FAISS.load_local(
        "vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def create_rag_chain():

    vector_store = load_vector_store()

    retriever = create_retriever(vector_store)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    return retriever, llm


def ask_question(question):

    retriever, llm = create_rag_chain()

    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    prompt = """
You are a helpful AI assistant.

Answer the user's question using ONLY the provided context.

If the answer is not available in the context, say:
"I could not find this information in the provided documents."

Context:
{context}

Question:
{question}

Answer:
""".format(
        context=context,
        question=question
    )

    response = llm.invoke(prompt)

    return response.content