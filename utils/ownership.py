from flask import abort


def get_owned_or_404(model, obj_id, current_user):
    """Load model by id scoped to current_user; 404 (not 403) if not found or not owned."""
    obj = model.query.filter_by(id=obj_id, user_id=current_user.id).first()
    if obj is None:
        abort(404)
    return obj
