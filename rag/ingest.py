import sys
from pathlib import Path
import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS

# Add parent directory to path to allow module imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from model.embeddings import embeddings
load_dotenv()


VECTORDB_PATH = os.getenv("VECTORDB_PATH", "./vectordb")



loader=TextLoader(r"docs\faq.txt", encoding="utf-8")
load_docs=loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=250,
    chunk_overlap=10,
)
docs=text_splitter.split_documents(load_docs)

# Create and save vector store


vectorstore = FAISS.from_documents(docs, embeddings)  
vectorstore.save_local(VECTORDB_PATH)   
print("Ingestion complete. Vector store saved at:", VECTORDB_PATH)  