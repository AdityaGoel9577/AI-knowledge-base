from urllib.parse import urlparse
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import login_manager
from models.user import User
from services.auth_service import register_user, authenticate

auth_bp = Blueprint("auth", __name__)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def _safe_next(next_url):
    """Return next_url only if it's a relative local path."""
    if not next_url:
        return None
    parsed = urlparse(next_url)
    if parsed.scheme or parsed.netloc or next_url.startswith("//"):
        return None
    return next_url


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if not username or not email or not password:
            flash("All fields are required.", "danger")
            return render_template("auth/signup.html")
        if len(password) < 8:
            flash("Password must be at least 8 characters.", "danger")
            return render_template("auth/signup.html")
        user, error = register_user(username, email, password)
        if error:
            flash(error, "danger")
            return render_template("auth/signup.html")
        login_user(user)
        flash("Account created. Welcome!", "success")
        return redirect(url_for("dashboard.index"))
    return render_template("auth/signup.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))
    if request.method == "POST":
        username_or_email = request.form.get("username_or_email", "").strip()
        password = request.form.get("password", "")
        user = authenticate(username_or_email, password)
        if not user:
            flash("Invalid credentials.", "danger")
            return render_template("auth/login.html")
        login_user(user)
        next_url = _safe_next(request.form.get("next") or request.args.get("next"))
        return redirect(next_url or url_for("dashboard.index"))
    return render_template("auth/login.html", next=request.args.get("next", ""))


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
