from datetime import datetime
from extensions import db
from models.chat import Chat
from models.message import Message
from models.document import Document
from utils.ownership import get_owned_or_404
from utils import ai_client
from flask import current_app


def create_chat(user, document_id):
    """Create a new chat for a document owned by user. Returns (chat, error)."""
    doc = Document.query.filter_by(id=document_id, user_id=user.id).first()
    if not doc:
        return None, "Document not found."
    chat = Chat(
        user_id=user.id,
        document_id=doc.id,
        title=doc.display_name,
    )
    db.session.add(chat)
    db.session.commit()
    return chat, None


def ask_question(chat, question):
    """
    Ask a question against the chat's document.
    Returns (message, was_truncated).
    """
    doc = chat.document
    text = doc.text_content or ""
    max_chars = current_app.config["MAX_PROMPT_CHARS"]
    was_truncated = len(text) > max_chars
    if was_truncated:
        text = text[:max_chars]

    prompt = ai_client.build_prompt(text, question)
    answer = ai_client.generate(prompt)

    msg = Message(chat_id=chat.id, question=question, answer=answer)
    db.session.add(msg)

    chat.updated_at = datetime.utcnow()
    db.session.commit()

    return msg, was_truncated


def get_messages(chat):
    return chat.messages.order_by(Message.timestamp).all()


def list_chats(user):
    return (
        Chat.query.filter_by(user_id=user.id)
        .order_by(Chat.updated_at.desc())
        .all()
    )


def rename_chat(chat_id, user, new_title):
    chat = get_owned_or_404(Chat, chat_id, user)
    chat.title = new_title.strip() or chat.title
    db.session.commit()


def delete_chat(chat_id, user):
    chat = get_owned_or_404(Chat, chat_id, user)
    db.session.delete(chat)
    db.session.commit()
