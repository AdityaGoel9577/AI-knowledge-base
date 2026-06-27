from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from services.upload_service import handle_upload, list_documents, delete_document

documents_bp = Blueprint("documents", __name__, url_prefix="/documents")


@documents_bp.before_request
@login_required
def require_login():
    pass


@documents_bp.route("/", methods=["GET", "POST"])
def list_documents_view():
    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename:
            flash("No file selected.", "warning")
            return redirect(url_for("documents.list_documents_view"))
        doc, error = handle_upload(file, current_user)
        if error:
            flash(error, "danger")
        else:
            flash(f'"{doc.display_name}" uploaded successfully.', "success")
        return redirect(url_for("documents.list_documents_view"))

    docs = list_documents(current_user)
    return render_template("documents/list.html", documents=docs)


@documents_bp.route("/<int:doc_id>/delete", methods=["POST"])
def delete(doc_id):
    delete_document(doc_id, current_user)
    flash("Document deleted.", "info")
    return redirect(url_for("documents.list_documents_view"))
