# Path: /config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Groq API Configuration
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    
    # Model Configuration
    # llama-3.1-8b-instant was shut down by Groq on 2026-08-16;
    # openai/gpt-oss-20b is the replacement Groq recommends.
    MODEL_NAME = "openai/gpt-oss-20b"
    # gpt-oss is a reasoning model: its reasoning tokens count toward MAX_TOKENS,
    # so a low effort keeps room for the answer and reduces latency.
    REASONING_EFFORT = "low"
    MAX_TOKENS = 3072
    TEMPERATURE = 0.8
    
    # RAG Configuration
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    VECTOR_STORE_PATH = "./data/chroma_db"
    
    # AutoGen Configuration
    MAX_ROUNDS = 10  # Plus de rounds pour débat complet
    TIMEOUT = 400
    
    # Document Processing
    MAX_DOCUMENTS = 10
    SUPPORTED_FORMATS = [".pdf", ".txt", ".md"]
    
    @classmethod
    def validate_config(cls):
        if not cls.GROQ_API_KEY:
            raise ValueError("Please set your GROQ_API_KEY in .env file")
        return True