import os
from dotenv import load_dotenv

load_dotenv()

CSV_PATH = os.getenv("CSV_PATH")
EXCEL_PATH = os.getenv("EXCEL_PATH")
DB_PATH = os.getenv("DB_PATH")
LOG_FILE = os.getenv("LOG_FILE")
