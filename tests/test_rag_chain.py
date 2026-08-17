from rag.rag_chain import ask_question


question = "What technologies are used to build the DStarix AI Assistant?"

answer = ask_question(question)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)