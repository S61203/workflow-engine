import uuid
from database import db


def generate_uuid():
    return str(uuid.uuid4())


class Rule(db.Model):
    __tablename__ = "rules"

    id = db.Column(db.String, primary_key=True, default=generate_uuid)

    step_id = db.Column(db.String, db.ForeignKey("steps.id"), nullable=False)

    condition = db.Column(db.String, nullable=False)
    next_step_id = db.Column(db.String, nullable=True)

    priority = db.Column(db.Integer, nullable=False)

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())