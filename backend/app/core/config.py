import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "GenAI Agent System"
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "groq").lower()
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    EMBEDDINGS_PROVIDER: str = os.getenv("EMBEDDINGS_PROVIDER", "huggingface").lower()
    
    # Paths for chroma DB and data folder, located at the root of the project
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
    CHROMA_PERSIST_DIRECTORY: str = os.path.join(BASE_DIR, "chroma_db")
    DATA_DIRECTORY: str = os.path.join(BASE_DIR, "data")

settings = Settings()
