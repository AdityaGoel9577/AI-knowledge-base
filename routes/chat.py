from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from flask_limiter.util import get_remote_address
from extensions import limiter
from models.chat import Chat
from models.document import Document
from services.chat_service import (
    create_chat, ask_question, get_messages,
    list_chats, rename_chat, delete_chat,
)
from utils.ownership import get_owned_or_404

chat_bp = Blueprint("chat", __name__, url_prefix="/chat")

AI_RATE_LIMIT = "20 per day;5 per minute"


def _user_key():
    if current_user.is_authenticated:
        return f"user:{current_user.id}"
    return get_remote_address()


@chat_bp.before_request
@login_required
def require_login():
    pass


@chat_bp.route("/", methods=["GET"])
def list_chats_view():
    chats = list_chats(current_user)
    docs = Document.query.filter_by(user_id=current_user.id).all()
    return render_template("chat/list.html", chats=chats, documents=docs)


@chat_bp.route("/new", methods=["GET", "POST"])
def new_chat():
    docs = Document.query.filter_by(user_id=current_user.id).all()
    if not docs:
        flash("Upload a document first before starting a chat.", "warning")
        return redirect(url_for("documents.list_documents_view"))

    if request.method == "POST":
        doc_id = request.form.get("document_id", type=int)
        chat, error = create_chat(current_user, doc_id)
        if error:
            flash(error, "danger")
            return render_template("chat/list.html", chats=list_chats(current_user),
                                   documents=docs)
        return redirect(url_for("chat.view_chat", chat_id=chat.id))

    # GET: pre-select doc from query param if provided
    preselect = request.args.get("doc", type=int)
    return render_template("chat/list.html",
                           chats=list_chats(current_user),
                           documents=docs,
                           preselect=preselect)


@chat_bp.route("/<int:chat_id>", methods=["GET", "POST"])
@limiter.limit(AI_RATE_LIMIT, key_func=_user_key, methods=["POST"],
               error_message="Too many questions — daily limit reached. Try again tomorrow.")
def view_chat(chat_id):
    chat = get_owned_or_404(Chat, chat_id, current_user)
    messages = get_messages(chat)

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if not question:
            flash("Please enter a question.", "warning")
            return redirect(url_for("chat.view_chat", chat_id=chat_id))
        msg, was_truncated = ask_question(chat, question)
        return render_template("chat/view.html", chat=chat,
                               messages=get_messages(chat),
                               was_truncated=was_truncated)

    return render_template("chat/view.html", chat=chat,
                           messages=messages, was_truncated=False)


@chat_bp.route("/<int:chat_id>/rename", methods=["POST"])
def rename(chat_id):
    new_title = request.form.get("title", "").strip()
    if new_title:
        rename_chat(chat_id, current_user, new_title)
        flash("Chat renamed.", "success")
    return redirect(url_for("chat.view_chat", chat_id=chat_id))


@chat_bp.route("/<int:chat_id>/delete", methods=["POST"])
def delete(chat_id):
    delete_chat(chat_id, current_user)
    flash("Chat deleted.", "info")
    return redirect(url_for("chat.list_chats_view"))
