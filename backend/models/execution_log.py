import uuid
from database import db


def generate_uuid():
    return str(uuid.uuid4())


class ExecutionLog(db.Model):
    __tablename__ = "execution_logs"

    id = db.Column(db.String, primary_key=True, default=generate_uuid)

    execution_id = db.Column(db.String, db.ForeignKey("executions.id"), nullable=False)

    step_name = db.Column(db.String, nullable=False)
    step_type = db.Column(db.String, nullable=False)

    evaluated_rules = db.Column(db.JSON)  # list of rule results

    selected_next_step = db.Column(db.String, nullable=True)

    status = db.Column(db.String)  # completed / failed

    approver_id = db.Column(db.String, nullable=True)

    error_message = db.Column(db.String, nullable=True)

    started_at = db.Column(db.DateTime, server_default=db.func.now())
    ended_at = db.Column(db.DateTime, nullable=True)