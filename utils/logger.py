import logging
import os
from dotenv import load_dotenv

load_dotenv()

log_level = os.getenv("LOG_LEVEL", "DEBUG").upper()
log_folder = os.getenv("LOG_FOLDER", "logs")

os.makedirs(log_folder, exist_ok=True)

log_file = os.path.join(log_folder, "report_automator.log")

logging.basicConfig(
    level=getattr(logging, log_level, logging.DEBUG),
    format="%(asctime)s — %(levelname)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ],
)

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)