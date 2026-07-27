from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory="vector_db",
    embedding_function=embedding,
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)

def retrieve_documents(query: str):
    return retriever.invoke(query)