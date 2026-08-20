"""Create the FAISS vector database for the RAG example."""

import os

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from mil_std_document import MIL_STD_DOCUMENT

load_dotenv()
VECTOR_STORE_PATH = os.getenv("VECTOR_STORE_PATH", r"C:\Users\Public\Documents\gemini-workshop-faiss")

document = Document(page_content=MIL_STD_DOCUMENT, metadata={"source": "RKT-MIL-STD-001"})

chunks = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100).split_documents([document])
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

vector_store = FAISS.from_documents(chunks, embeddings)

os.makedirs(VECTOR_STORE_PATH, exist_ok=True)
vector_store.save_local(VECTOR_STORE_PATH)
print(f"Vector database created: {VECTOR_STORE_PATH}")
