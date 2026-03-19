import uuid
from database import db


def generate_uuid():
    return str(uuid.uuid4())


class Step(db.Model):
    __tablename__ = "steps"

    id = db.Column(db.String, primary_key=True, default=generate_uuid)
    workflow_id = db.Column(db.String, db.ForeignKey("workflows.id"), nullable=False)

    name = db.Column(db.String, nullable=False)
    step_type = db.Column(db.String, nullable=False)
    order = db.Column(db.Integer, nullable=False)

    step_metadata = db.Column(db.JSON)  # ✅ FIXED

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())