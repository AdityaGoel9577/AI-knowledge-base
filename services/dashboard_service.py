from models.document import Document
from models.chat import Chat
from models.message import Message
from extensions import db


def get_stats(user):
    doc_count = Document.query.filter_by(user_id=user.id).count()

    chat_count = Chat.query.filter_by(user_id=user.id).count()

    question_count = (
        db.session.query(db.func.count(Message.id))
        .join(Chat, Chat.id == Message.chat_id)
        .filter(Chat.user_id == user.id)
        .scalar()
    )

    storage_bytes = (
        db.session.query(db.func.sum(Document.filesize))
        .filter(Document.user_id == user.id)
        .scalar()
    ) or 0

    return {
        "doc_count": doc_count,
        "chat_count": chat_count,
        "question_count": question_count,
        "storage_bytes": storage_bytes,
        "storage_human": _human_size(storage_bytes),
    }


def _human_size(b):
    for unit in ("B", "KB", "MB", "GB"):
        if b < 1024:
            return f"{b:.1f} {unit}"
        b /= 1024
    return f"{b:.1f} TB"
