from rag.retriever import rag_query
from langchain.tools import tool


@tool
def rag_tool(query: str) -> dict:
    """
    Runs a RAG query against a FAISS vector store and returns an answer.

    Args:
        query (str): User query

    Returns:
        dict: status and answer
    """
    return rag_query(query)