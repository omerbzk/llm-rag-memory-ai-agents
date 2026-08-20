# Gemini LLM Workshop

This repository is a small, hands-on workshop for learning three common LLM application patterns with Google Gemini and LangChain:

1. Basic LLM usage
2. Retrieval-augmented generation (RAG)
3. Tool-using agents

## Prerequisites

- Python 3.10 or later
- A Google AI API key

## 1. LLM Basics

### Create the project environment

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Install dependencies

Install the required libraries:

```powershell
pip install -r requirements.txt
```

The basic example uses:

- `langchain`
- `langchain-google-genai`
- `python-dotenv`

### Configure the Gemini API key

Copy the example environment file and add your key:

```powershell
Copy-Item .env.example .env
```

```env
GOOGLE_API_KEY="your_google_ai_api_key"
```

### Make your first Gemini request

Run the basic chat example:

```powershell
python main.py
```

## 2. Retrieval-Augmented Generation (RAG)

The RAG example answers questions using a fictional technical document.

### Project files

- `mil_std_document.py`: sample technical document
- `create_vector_db.py`: creates the FAISS vector database
- `rag.py`: retrieves relevant document sections and generates an answer

### Dependencies

The RAG example additionally uses:

- `langchain-community`
- `langchain-text-splitters`
- `faiss-cpu`

All dependencies are already listed in `requirements.txt`:

```powershell
pip install -r requirements.txt
```

### Create the vector database

Build the database once before asking RAG or agent questions:

```powershell
python create_vector_db.py
```

Then run the RAG example:

```powershell
python rag.py
```

The fictional MIL-STD-style document was created for this workshop. For additional reference material, see [LLM RAG, Memory, AI Agents](https://github.com/turkiyeyapayzekaakademisi/llm-rag-memory-ai-agents).

> On Windows, FAISS can fail when writing through folder paths containing non-ASCII characters. The workshop therefore stores its index by default in `C:\Users\Public\Documents\gemini-workshop-faiss`.

## 3. Agent

The agent can decide between two tools:

- A general-purpose question tool
- A RAG tool for questions about `RKT-MIL-STD-001`

Start the interactive agent after building the vector database:

```powershell
python agent.py
```

Type `exit` or `quit` to close the session.
