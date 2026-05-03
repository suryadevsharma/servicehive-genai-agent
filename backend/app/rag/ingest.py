import os
import sys

# Ensure backend path is recognized when running this script
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.app.core.config import settings
from backend.app.rag.retriever import get_vectorstore

def load_documents(data_dir):
    documents = []
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"Created data directory at {data_dir}. Please add some .txt or .pdf files and re-run.")
        return documents

    for filename in os.listdir(data_dir):
        filepath = os.path.join(data_dir, filename)
        if filename.endswith(".txt"):
            try:
                loader = TextLoader(filepath, encoding="utf-8")
                documents.extend(loader.load())
                print(f"Loaded {filename}")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
        elif filename.endswith(".pdf"):
            try:
                loader = PyPDFLoader(filepath)
                documents.extend(loader.load())
                print(f"Loaded {filename}")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
    return documents

def chunk_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

def ingest():
    print("Loading documents...")
    docs = load_documents(settings.DATA_DIRECTORY)
    if not docs:
        print("No documents to ingest.")
        return
    
    print(f"Splitting {len(docs)} documents into chunks...")
    chunks = chunk_documents(docs)
    print(f"Total chunks: {len(chunks)}")

    print("Initializing vector store...")
    vectorstore = get_vectorstore()
    
    print("Adding documents to vector store...")
    vectorstore.add_documents(chunks)
    print("Ingestion complete!")

if __name__ == "__main__":
    ingest()
