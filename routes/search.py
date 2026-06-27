from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from services.search_service import search as do_search

search_bp = Blueprint("search", __name__, url_prefix="/search")


@search_bp.before_request
@login_required
def require_login():
    pass


@search_bp.route("/")
def search():
    query = request.args.get("q", "").strip()
    results = do_search(current_user, query)
    return render_template("search/results.html", query=query, results=results)
