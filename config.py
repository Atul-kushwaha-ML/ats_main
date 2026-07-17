import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    UPLOAD_FOLDER = "uploads"
    LLM_MODEL = "llama-3.3-70b-versatile"