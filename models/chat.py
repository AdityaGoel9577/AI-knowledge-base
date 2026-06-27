from datetime import datetime
from extensions import db


class Chat(db.Model):
    __tablename__ = "chats"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    document_id = db.Column(db.Integer, db.ForeignKey("documents.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    messages = db.relationship("Message", backref="chat", lazy="dynamic",
                               order_by="Message.timestamp",
                               cascade="all, delete-orphan")

    __table_args__ = (
        db.Index("ix_chats_user_updated", "user_id", "updated_at"),
        db.Index("ix_chats_document", "document_id"),
    )

    def __repr__(self):
        return f"<Chat {self.title}>"
