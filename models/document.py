from datetime import datetime
from extensions import db


class Document(db.Model):
    __tablename__ = "documents"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    display_name = db.Column(db.String(255), nullable=False)
    storage_key = db.Column(db.String(512), nullable=False)
    filesize = db.Column(db.Integer, nullable=False)
    content_hash = db.Column(db.String(64))
    upload_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    text_content = db.Column(db.Text)

    chats = db.relationship("Chat", backref="document", lazy="dynamic",
                            cascade="all, delete-orphan")

    __table_args__ = (
        db.Index("ix_documents_user_date", "user_id", "upload_date"),
    )

    def __repr__(self):
        return f"<Document {self.display_name}>"
