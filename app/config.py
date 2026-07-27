import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview").strip()
NCBI_EMAIL = os.getenv("NCBI_EMAIL", "student@example.com").strip()
NCBI_TOOL = os.getenv("NCBI_TOOL", "ai-biotech-knowledge-hub").strip()

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
MAX_PDF_PAGES = 15
REQUEST_TIMEOUT_SECONDS = 20.0
