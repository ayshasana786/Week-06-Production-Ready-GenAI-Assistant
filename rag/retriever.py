def create_retriever(vector_store):

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 2}
    )

    return retriever