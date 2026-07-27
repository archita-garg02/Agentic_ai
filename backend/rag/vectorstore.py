from langchain_chroma import Chroma

from .loader import load_documents
from .splitter import split_documents
from .embeddings import embedding_model


documents = load_documents()

chunks = split_documents(documents)

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="vector_db",
)



print("Vector database created successfully.")