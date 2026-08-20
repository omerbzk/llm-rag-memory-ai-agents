"""Basic Gemini chat example."""
import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("GOOGLE_API_KEY is missing. Add it to the .env file.")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
prompt = ChatPromptTemplate.from_messages(
    [("system", "You explain technical topics clearly."), ("human", "Topic: {topic}")]
)
response = model.invoke(prompt.format_messages(topic="What are large language models? Answer in one sentence."))
print(response.content)
