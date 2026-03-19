import uuid
from database import db


def generate_uuid():
    return str(uuid.uuid4())


class Execution(db.Model):
    __tablename__ = "executions"

    id = db.Column(db.String, primary_key=True, default=generate_uuid)

    workflow_id = db.Column(db.String, db.ForeignKey("workflows.id"), nullable=False)
    workflow_version = db.Column(db.Integer, nullable=False)

    status = db.Column(
        db.String,
        default="pending"
    )  # pending, in_progress, completed, failed, canceled

    data = db.Column(db.JSON)

    current_step_id = db.Column(db.String, nullable=True)

    retries = db.Column(db.Integer, default=0)

    triggered_by = db.Column(db.String, nullable=True)

    started_at = db.Column(db.DateTime, server_default=db.func.now())
    ended_at = db.Column(db.DateTime, nullable=True)