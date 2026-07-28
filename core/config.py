import os

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Config:

    ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Daria")

    MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

    MAX_HISTORY = int(os.getenv("MAX_HISTORY", "20"))

    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

    OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "30"))

    OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.4"))

    TESSERACT_PATH = os.getenv(
        "TESSERACT_PATH",
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    DB_PATH = os.getenv(
        "DB_PATH",
        os.path.join(BASE_DIR, "data", "daria.db")
    )

