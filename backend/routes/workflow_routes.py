from flask import Blueprint, request, jsonify
from models import Workflow, Step, Rule
from database import db

workflow_bp = Blueprint("workflow", __name__)


# -------------------------------
# CREATE WORKFLOW
# -------------------------------
@workflow_bp.route("/workflows", methods=["POST"])
def create_workflow():

    data = request.json

    workflow = Workflow(
        name=data.get("name"),
        input_schema=data.get("input_schema", {})
    )

    db.session.add(workflow)
    db.session.commit()

    return jsonify({
        "message": "Workflow created",
        "workflow_id": workflow.id
    })


# -------------------------------
# GET ALL WORKFLOWS
# -------------------------------
@workflow_bp.route("/workflows", methods=["GET"])
def get_workflows():

    workflows = Workflow.query.all()

    result = []

    for w in workflows:
        result.append({
            "id": w.id,
            "name": w.name,
            "version": w.version,
            "is_active": w.is_active
        })

    return jsonify(result)


# -------------------------------
# GET SINGLE WORKFLOW
# -------------------------------
@workflow_bp.route("/workflows/<workflow_id>", methods=["GET"])
def get_workflow(workflow_id):

    workflow = Workflow.query.get(workflow_id)

    if not workflow:
        return jsonify({"error": "Workflow not found"}), 404

    steps = Step.query.filter_by(workflow_id=workflow_id).all()

    steps_data = []

    for step in steps:

        rules = Rule.query.filter_by(step_id=step.id).all()

        rules_data = []

        for rule in rules:
            rules_data.append({
                "id": rule.id,
                "condition": rule.condition,
                "next_step_id": rule.next_step_id,
                "priority": rule.priority
            })

        steps_data.append({
            "id": step.id,
            "name": step.name,
            "step_type": step.step_type,
            "order": step.order,
            "rules": rules_data
        })

    return jsonify({
        "id": workflow.id,
        "name": workflow.name,
        "version": workflow.version,
        "steps": steps_data
    })

# -------------------------------
# SET START STEP
# -------------------------------
@workflow_bp.route("/workflows/<workflow_id>/start", methods=["PUT"])
def set_start_step(workflow_id):

    data = request.json

    workflow = Workflow.query.get(workflow_id)

    if not workflow:
        return jsonify({"error": "Workflow not found"}), 404

    workflow.start_step_id = data.get("start_step_id")

    db.session.commit()

    return jsonify({"message": "Start step updated"})