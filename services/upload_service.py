from extensions import db
from models.document import Document
from utils import file_helper
from utils.ownership import get_owned_or_404


def handle_upload(file, user):
    """
    Validate, save, extract text, and persist a Document.
    Returns (document, error_message).
    """
    filename = file.filename or ""
    if not filename or not file_helper.allowed_extension(filename):
        return None, "File type not allowed. Upload PDF, DOCX, TXT, or Markdown."

    ext = filename.rsplit(".", 1)[-1].lower()
    if not file_helper.check_magic_bytes(file.stream, ext):
        return None, "File content does not match its extension. Upload rejected."

    # Check for duplicate by content_hash (read full stream to hash, then reset)
    import hashlib, io
    file.stream.seek(0)
    raw = file.stream.read()
    content_hash = hashlib.sha256(raw).hexdigest()
    file.stream.seek(0)

    existing = Document.query.filter_by(
        user_id=user.id, content_hash=content_hash
    ).first()
    if existing:
        return None, (
            f'This file is identical to "{existing.display_name}" '
            f"which you already uploaded."
        )

    try:
        storage_key, filesize, _ = file_helper.save_file(file.stream, filename)
    except Exception:
        return None, "Failed to save the file. Please try again."

    reader = file_helper.get_reader(ext)
    try:
        text_content = reader.extract_text(storage_key)
    except ValueError as e:
        file_helper.delete_file(storage_key)
        return None, str(e)
    except Exception:
        file_helper.delete_file(storage_key)
        return None, "Failed to read the file. It may be corrupt or password-protected."

    doc = Document(
        user_id=user.id,
        display_name=filename,
        storage_key=storage_key,
        filesize=filesize,
        content_hash=content_hash,
        text_content=text_content,
    )
    db.session.add(doc)
    db.session.commit()
    return doc, None


def list_documents(user):
    return (
        Document.query.filter_by(user_id=user.id)
        .order_by(Document.upload_date.desc())
        .all()
    )


def delete_document(doc_id, user):
    doc = get_owned_or_404(Document, doc_id, user)
    file_helper.delete_file(doc.storage_key)
    db.session.delete(doc)
    db.session.commit()
