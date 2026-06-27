import os
from flask import current_app
from pypdf import PdfReader


def extract_text(storage_key):
    """Extract text from a PDF with page and character caps."""
    cfg = current_app.config
    max_pages = cfg["MAX_PDF_PAGES"]
    max_page_chars = cfg["MAX_PAGE_CHARS"]
    max_total = cfg["MAX_EXTRACTED_CHARS"]

    path = os.path.join(cfg["UPLOAD_FOLDER"], storage_key)
    reader = PdfReader(path)

    if len(reader.pages) > max_pages:
        raise ValueError(
            f"PDF has {len(reader.pages)} pages, exceeding the {max_pages}-page limit."
        )

    parts = []
    total = 0
    for page in reader.pages:
        text = page.extract_text() or ""
        if len(text) > max_page_chars:
            text = text[:max_page_chars]
        if total + len(text) > max_total:
            text = text[: max_total - total]
            parts.append(text)
            break
        parts.append(text)
        total += len(text)

    return "\n".join(parts)
