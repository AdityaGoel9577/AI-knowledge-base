from extensions import db
from models.user import User


def register_user(username, email, password):
    """Create a new user. Returns (user, error_message)."""
    if User.query.filter(db.func.lower(User.username) == username.lower()).first():
        return None, "Username already taken."
    if User.query.filter(db.func.lower(User.email) == email.lower()).first():
        return None, "An account with that email already exists."
    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user, None


def authenticate(username_or_email, password):
    """Return user on success, None on failure (single generic message)."""
    user = User.query.filter(
        db.func.lower(User.username) == username_or_email.lower()
    ).first()
    if not user:
        user = User.query.filter(
            db.func.lower(User.email) == username_or_email.lower()
        ).first()
    if user and user.check_password(password):
        return user
    return None
