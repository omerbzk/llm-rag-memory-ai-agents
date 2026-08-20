"""Ask questions about the workshop technical document."""

import os

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

load_dotenv()
VECTOR_STORE_PATH = os.getenv("VECTOR_STORE_PATH", r"C:\Users\Public\Documents\gemini-workshop-faiss")
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
vector_store = FAISS.load_local(VECTOR_STORE_PATH, embeddings, allow_dangerous_deserialization=True)
retriever = vector_store.as_retriever(search_kwargs={"k": 3})
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Answer only using the context. If missing, say: 'This information is not available in the document.'"),
        ("human", "Context: {context}\n\nQuestion: {question}"),
    ]
)
chain = prompt | ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite") | StrOutputParser()


def ask_document(question: str) -> str:
    documents = retriever.invoke(question)
    context = "\n\n".join(document.page_content for document in documents)
    return chain.invoke({"context": context, "question": question})


if __name__ == "__main__":
    print(ask_document("What is the maximum operating temperature of the electronic control unit?"))
