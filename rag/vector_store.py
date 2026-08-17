from pathlib import Path

from langchain_community.vectorstores import FAISS

from rag.embeddings import create_embeddings


VECTOR_STORE_PATH = "vector_store"


def create_vector_store(chunks):

    embeddings = create_embeddings()

    vector_store = FAISS.from_texts(
        chunks,
        embeddings
    )

    return vector_store


def save_vector_store(vector_store):

    Path(VECTOR_STORE_PATH).mkdir(exist_ok=True)

    vector_store.save_local(VECTOR_STORE_PATH)

    print("FAISS vector store saved successfully!")


def load_vector_store():

    embeddings = create_embeddings()

    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def add_documents_to_vector_store(chunks):

    embeddings = create_embeddings()

    vector_store_path = Path(VECTOR_STORE_PATH)

    if (
        vector_store_path.exists()
        and (vector_store_path / "index.faiss").exists()
        and (vector_store_path / "index.pkl").exists()
    ):

        vector_store = load_vector_store()

        vector_store.add_texts(
            chunks
        )

    else:

        vector_store = FAISS.from_texts(
            chunks,
            embeddings
        )

    save_vector_store(vector_store)

    return vector_store