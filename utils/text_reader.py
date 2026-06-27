import os
from flask import current_app


def extract_text(storage_key):
    """Read a plain-text file with character cap, UTF-8 safe."""
    cfg = current_app.config
    max_total = cfg["MAX_EXTRACTED_CHARS"]

    path = os.path.join(cfg["UPLOAD_FOLDER"], storage_key)
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read(max_total)
