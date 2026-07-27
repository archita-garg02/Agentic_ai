from langchain.tools import tool

from rag.retriever import retrieve_documents


@tool
def resume_tool(question: str) -> str:
    """
    Answer questions related to the resume.
    """

    docs = retrieve_documents(question)

    if not docs:
        return "No resume information found."

    return "\n\n".join(doc.page_content for doc in docs)