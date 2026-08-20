"""Tools used by the simple workshop agent."""

from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

from rag import ask_document


@tool
def general_question(question: str) -> str:
    """Use for general questions that are not about RKT-MIL-STD-001."""
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite").invoke(question).content


@tool
def document_question(question: str) -> str:
    """Use for questions about the RKT-MIL-STD-001 technical document."""
    return ask_document(question)
