import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-fallback-change-me")
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
    ALLOWED_EXTENSIONS = {"pdf", "docx", "txt", "md", "markdown"}
    MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20 MB

    MAX_PDF_PAGES = 300
    MAX_PAGE_CHARS = 200_000
    MAX_EXTRACTED_CHARS = 1_000_000
    MAX_PROMPT_CHARS = 30_000

    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
