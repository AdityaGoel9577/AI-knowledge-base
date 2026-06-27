from models.document import Document
from models.chat import Chat
from models.message import Message
from extensions import db


def search(user, query):
    """
    Case-insensitive LIKE search over the user's documents and chats.
    Returns {"documents": [...], "chats": [...]}
    """
    if not query or not query.strip():
        return {"documents": [], "chats": []}

    term = f"%{_escape_like(query.strip())}%"

    docs = Document.query.filter(
        Document.user_id == user.id,
        db.or_(
            Document.display_name.ilike(term),
            Document.text_content.ilike(term),
        ),
    ).all()

    # Chats that match by title or by any message content
    chat_ids_from_messages = (
        db.session.query(Message.chat_id)
        .join(Chat, Chat.id == Message.chat_id)
        .filter(
            Chat.user_id == user.id,
            db.or_(
                Message.question.ilike(term),
                Message.answer.ilike(term),
            ),
        )
        .distinct()
        .subquery()
    )

    chats = Chat.query.filter(
        Chat.user_id == user.id,
        db.or_(
            Chat.title.ilike(term),
            Chat.id.in_(chat_ids_from_messages),
        ),
    ).all()

    return {"documents": docs, "chats": chats}


def _escape_like(term):
    """Escape LIKE special characters % and _ in the user's query."""
    return term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
