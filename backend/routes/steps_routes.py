from flask import Blueprint, request, jsonify
from models import Step
from database import db

step_bp = Blueprint("step", __name__)


# -------------------------------
# ADD STEP
# -------------------------------
@step_bp.route("/workflows/<workflow_id>/steps", methods=["POST"])
def add_step(workflow_id):

    data = request.json

    step = Step(
        workflow_id=workflow_id,
        name=data.get("name"),
        step_type=data.get("step_type"),
        order=data.get("order"),
        step_metadata=data.get("step_metadata", {})
    )

    db.session.add(step)
    db.session.commit()

    return jsonify({
        "message": "Step added",
        "step_id": step.id
    })


# -------------------------------
# GET STEPS
# -------------------------------
@step_bp.route("/workflows/<workflow_id>/steps", methods=["GET"])
def get_steps(workflow_id):

    steps = Step.query.filter_by(workflow_id=workflow_id).all()

    result = []

    for step in steps:
        result.append({
            "id": step.id,
            "name": step.name,
            "step_type": step.step_type,
            "order": step.order,
            "metadata": step.step_metadata
        })

    return jsonify(result)


# -------------------------------
# UPDATE STEP
# -------------------------------
@step_bp.route("/steps/<step_id>", methods=["PUT"])
def update_step(step_id):

    step = Step.query.get(step_id)

    if not step:
        return jsonify({"error": "Step not found"}), 404

    data = request.json

    step.name = data.get("name", step.name)
    step.step_type = data.get("step_type", step.step_type)
    step.order = data.get("order", step.order)
    step.step_metadata = data.get("step_metadata", step.step_metadata)

    db.session.commit()

    return jsonify({"message": "Step updated"})


# -------------------------------
# DELETE STEP
# -------------------------------
@step_bp.route("/steps/<step_id>", methods=["DELETE"])
def delete_step(step_id):

    step = Step.query.get(step_id)

    if not step:
        return jsonify({"error": "Step not found"}), 404

    db.session.delete(step)
    db.session.commit()

    return jsonify({"message": "Step deleted"})