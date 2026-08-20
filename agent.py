"""Run a simple tool-using workshop agent."""

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

from tools import document_question, general_question

load_dotenv()
agent = create_agent(
    model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite"),
    tools=[general_question, document_question],
    system_prompt=(
        "You are a helpful assistant. Use document_question for RKT-MIL-STD-001 "
        "questions and general_question for all other questions."
    ),
    checkpointer=InMemorySaver(),
)
config = {"configurable": {"thread_id": "workshop-user"}}
message_count = 0

print("Agent started. Type 'exit' to stop.")
while True:
    question = input("You: ").strip()
    if question.lower() in {"exit", "quit"}:
        break
    if question:
        result = agent.invoke({"messages": [{"role": "user", "content": question}]}, config=config)
        new_messages = result["messages"][message_count:]
        message_count = len(result["messages"])

        selected_tools = []
        for message in new_messages:
            for tool_call in getattr(message, "tool_calls", []):
                selected_tools.append(tool_call["name"])

        if selected_tools:
            print(f"Tools used: {', '.join(selected_tools)}")
        else:
            print("No tool used.")

        print(f"Assistant: {result['messages'][-1].text}")
