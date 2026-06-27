from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    documents = db.relationship("Document", backref="owner", lazy="dynamic",
                                cascade="all, delete-orphan")
    chats = db.relationship("Chat", backref="owner", lazy="dynamic",
                            cascade="all, delete-orphan")

    __table_args__ = (
        db.Index("ix_users_username_lower", db.func.lower(username), unique=True),
        db.Index("ix_users_email_lower", db.func.lower(email), unique=True),
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.username}>"
