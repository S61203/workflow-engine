import uuid
from database import db


def generate_uuid():
    return str(uuid.uuid4())


class Workflow(db.Model):
    __tablename__ = "workflows"

    id = db.Column(db.String, primary_key=True, default=generate_uuid)
    name = db.Column(db.String, nullable=False)
    version = db.Column(db.Integer, default=1)
    is_active = db.Column(db.Boolean, default=True)
    input_schema = db.Column(db.JSON)
    start_step_id = db.Column(db.String, nullable=True)

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())