from flask import Blueprint, render_template
from flask_login import login_required, current_user
from services.dashboard_service import get_stats

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    stats = get_stats(current_user)
    return render_template("dashboard/index.html", stats=stats)
