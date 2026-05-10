import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    INPUT_DIR = os.getenv("INPUT_FOLDER", "data/raw")
    OUTPUT_DIR = os.getenv("OUTPUT_FOLDER", "data/reports")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "DEBUG").upper()
    LOG_FOLDER = os.getenv("LOG_FOLDER", "logs")
    SENDER = os.getenv("EMAIL_SENDER")
    PASSWORD = os.getenv("EMAIL_PASSWORD")
    RECIPIENT = os.getenv("EMAIL_RECIPIENT")
    
    @classmethod
    def validate(cls):
        """Check all required configs are present and create folders"""
        required = ["INPUT_DIR", "OUTPUT_DIR", "LOG_LEVEL", "LOG_FOLDER"]
        missing = [key for key in required if not getattr(cls, key, None)]
        if missing:
            raise ValueError(f"Missing required config: {missing}")
        os.makedirs(cls.INPUT_DIR, exist_ok=True)
        os.makedirs(cls.OUTPUT_DIR, exist_ok=True)
        os.makedirs(cls.LOG_FOLDER, exist_ok=True)