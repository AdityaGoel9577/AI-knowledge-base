import os
from flask import current_app
from docx import Document


def extract_text(storage_key):
    """Extract text from a DOCX file with character cap."""
    cfg = current_app.config
    max_total = cfg["MAX_EXTRACTED_CHARS"]

    path = os.path.join(cfg["UPLOAD_FOLDER"], storage_key)
    doc = Document(path)

    parts = []
    total = 0
    for para in doc.paragraphs:
        text = para.text
        if total + len(text) > max_total:
            parts.append(text[: max_total - total])
            break
        parts.append(text)
        total += len(text)

    return "\n".join(parts)
