# Generative AI Agent System

A production-ready Generative AI agent system built with FastAPI, Streamlit, LangChain, and ChromaDB.

## System Architecture

The system follows a modular, client-server architecture:
- **Frontend (Client)**: A Streamlit application providing a chat-based user interface. It maintains the user's session and displays chat history.
- **Backend API (Server)**: A FastAPI application that exposes a `/api/chat` endpoint. It receives user queries and session IDs, and passes them to the AI Agent.
- **AI Agent Core**: Built using LangChain's Tool Calling Agent (`create_tool_calling_agent`). It uses a large language model (e.g., Groq's Llama3 or OpenAI GPT) to reason about the user query and decide whether to answer directly or use tools.
- **Tools**:
  - **Calculator**: Evaluates mathematical expressions safely using `numexpr`.
  - **Web Search**: Queries the internet using DuckDuckGo to answer questions about recent events.
  - **Knowledge Base (RAG)**: Uses ChromaDB to retrieve semantically relevant chunks of documents.
- **RAG Pipeline**:
  - **Ingestion**: Reads `.txt` and `.pdf` files from the `data/` directory, chunks them using a `RecursiveCharacterTextSplitter`, and embeds them into a local ChromaDB instance.
  - **Embeddings**: Uses HuggingFace embeddings (`all-MiniLM-L6-v2`) or OpenAI embeddings.

## Features
- **AI Agent Workflow**: Reason-based decision making with tool selection.
- **RAG System**: Ingest documents (`.txt`, `.pdf`) to a local ChromaDB vector store and perform semantic retrieval.
- **Tools**: Web Search (DuckDuckGo), Knowledge Base Retrieval, and Calculator.
- **Backend API**: FastAPI backend to serve the agent with conversation memory.
- **Frontend UI**: Streamlit interface.
- **Modular Architecture**: Easy to swap LLMs (Groq / OpenAI) or Embeddings (HuggingFace / OpenAI).

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   Copy `.env.example` to `.env` and fill in your API keys (Groq is set as the default free option).
   ```bash
   cp .env.example .env
   ```

3. **Ingest Documents (RAG)**
   Place any `.txt` or `.pdf` files in the `data/` directory, then run:
   ```bash
   python backend/app/rag/ingest.py
   ```
   This will populate the local `chroma_db/`.

4. **Start the Backend**
   Ensure you are in the root directory:
   ```bash
   python -m uvicorn backend.app.main:app --reload
   ```
   The API will be available at `http://localhost:8000`.

5. **Start the Frontend**
   In a new terminal window:
   ```bash
   streamlit run frontend/app.py
   ```
   This will open the chat interface in your browser.

## Deployment Instructions

To deploy this application to a production environment (e.g., AWS, GCP, Render, Railway):

### Backend (FastAPI)
1. Use a production-ready WSGI/ASGI server like `gunicorn` with `uvicorn` workers:
   ```bash
   gunicorn backend.app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```
2. Containerize the backend using a `Dockerfile`:
   ```dockerfile
   FROM python:3.10-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```
3. Store environment variables securely in the deployment platform's secret manager.
4. For persistent Vector DB storage, mount a volume to the `chroma_db/` directory, or switch to a cloud-hosted Vector DB like Pinecone or hosted Chroma.

### Frontend (Streamlit)
1. Containerize similarly, but run Streamlit:
   ```dockerfile
   FROM python:3.10-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["streamlit", "run", "frontend/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```
2. Update the `API_URL` in `frontend/app.py` from `http://localhost:8000/api/chat` to the production URL of your backend.
3. Deploy to Streamlit Community Cloud (for easy sharing) or containerize and deploy alongside the backend.
