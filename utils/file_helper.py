import hashlib
import os
import uuid
from flask import current_app
from werkzeug.utils import secure_filename

MAGIC_BYTES = {
    "pdf": b"%PDF",
    "docx": b"PK\x03\x04",
}


def allowed_extension(filename):
    ext = _get_ext(filename)
    return ext in current_app.config["ALLOWED_EXTENSIONS"]


def check_magic_bytes(file_stream, extension):
    """Return True if the file's leading bytes match the expected magic."""
    magic = MAGIC_BYTES.get(extension)
    if magic is None:
        return True  # txt / md have no magic bytes to check
    header = file_stream.read(len(magic))
    file_stream.seek(0)
    return header == magic


def save_file(file_stream, original_filename):
    """
    Save file_stream to uploads/ using a UUID storage_key.
    Returns (storage_key, filesize, content_hash).
    """
    ext = _get_ext(original_filename)
    storage_key = f"{uuid.uuid4().hex}.{ext}"
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    dest = os.path.join(upload_folder, storage_key)

    hasher = hashlib.sha256()
    size = 0
    file_stream.seek(0)
    with open(dest, "wb") as f:
        for chunk in iter(lambda: file_stream.read(65536), b""):
            f.write(chunk)
            hasher.update(chunk)
            size += len(chunk)

    return storage_key, size, hasher.hexdigest()


def delete_file(storage_key):
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    path = os.path.join(upload_folder, storage_key)
    if os.path.exists(path):
        os.remove(path)


def get_reader(extension):
    """Return the correct reader module for the given extension."""
    from utils import pdf_reader, docx_reader, text_reader, markdown_reader
    mapping = {
        "pdf": pdf_reader,
        "docx": docx_reader,
        "txt": text_reader,
        "md": markdown_reader,
        "markdown": markdown_reader,
    }
    return mapping.get(extension)


def _get_ext(filename):
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
