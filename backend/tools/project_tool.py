from langchain.tools import tool

from rag.retriever import retrieve_documents


@tool
def project_tool(project_name: str) -> str:
    """
    Search project documentation.
    """

    docs = retrieve_documents(project_name)

    if not docs:
        return "Project not found."

    return "\n\n".join(doc.page_content for doc in docs)