import sys
from pathlib import Path
import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Add parent directory to path to allow module imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from model.model import model
from model.embeddings import embeddings


load_dotenv()


VECTORDB_PATH = os.getenv("VECTORDB_PATH", "./vectordb")


def rag_query(query: str) -> dict:
    """
    Runs a RAG query against a FAISS vector store and returns an answer.

    Args:
        query (str): User query

    Returns:
        dict: status and answer
    """

    try:
        
        # Load vector store
        vectorstore = FAISS.load_local(
            VECTORDB_PATH,
            embeddings,
            allow_dangerous_deserialization=True,
        )

        retriever = vectorstore.as_retriever()

        # Prompt
        prompt = ChatPromptTemplate.from_template("""
        You are an expert assistant. Answer the user's question **strictly using the information provided in the context**.

        Rules:
        1. If the context contains the answer, give a clear, concise, and accurate answer.
        2. If the answer is not fully present in the context:
        - Provide a short helpful response based only on general knowledge.
        - Do NOT hallucinate any facts.
        3. Always mention in one sentence if the information was missing or incomplete.

        <context>
        {context}
        </context>

        Question: {input}
        """)

        chain = (
            {"context": retriever, "input": RunnablePassthrough()}
            | prompt
            | model
            | StrOutputParser()
        )

        answer = chain.invoke(query)

        return {
            "status": "success",
            "answer": answer,
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e),
        }

# print(rag_query("Moral of the story woodcutter and the axe?")) # for testing purposes