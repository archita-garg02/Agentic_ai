from langchain.tools import tool

from rag.retriever import retrieve_documents


@tool
def search_portfolio(query: str) -> str:
    """
    Search the portfolio knowledge base.
    """

    docs = retrieve_documents(query)

    if not docs:
        return "No relevant information found."

    context = "\n\n".join(doc.page_content for doc in docs)

    return context