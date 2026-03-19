from flask import Blueprint, request, jsonify
from models import Execution, ExecutionLog
from database import db
from services.execution_engine import execute_workflow

execution_bp = Blueprint("execution", __name__)


# -------------------------------
# EXECUTE WORKFLOW
# -------------------------------
@execution_bp.route("/workflows/<workflow_id>/execute", methods=["POST"])
def run_workflow(workflow_id):

    input_data = request.json

    result = execute_workflow(workflow_id, input_data)

    return jsonify(result)


# -------------------------------
# GET EXECUTION DETAILS
# -------------------------------
@execution_bp.route("/executions/<execution_id>", methods=["GET"])
def get_execution(execution_id):

    execution = Execution.query.get(execution_id)

    if not execution:
        return jsonify({"error": "Execution not found"}), 404

    logs = ExecutionLog.query.filter_by(execution_id=execution_id).all()

    logs_data = []

    for log in logs:
        logs_data.append({
            "step_name": log.step_name,
            "step_type": log.step_type,
            "evaluated_rules": log.evaluated_rules,
            "selected_next_step": log.selected_next_step,
            "status": log.status,
            "started_at": str(log.started_at),
            "ended_at": str(log.ended_at)
        })

    return jsonify({
        "execution_id": execution.id,
        "status": execution.status,
        "data": execution.data,
        "logs": logs_data
    })


# -------------------------------
# CANCEL EXECUTION
# -------------------------------
@execution_bp.route("/executions/<execution_id>/cancel", methods=["POST"])
def cancel_execution(execution_id):

    execution = Execution.query.get(execution_id)

    if not execution:
        return jsonify({"error": "Execution not found"}), 404

    execution.status = "canceled"
    db.session.commit()

    return jsonify({"message": "Execution canceled"})


# -------------------------------
# RETRY EXECUTION (Basic)
# -------------------------------
@execution_bp.route("/executions/<execution_id>/retry", methods=["POST"])
def retry_execution(execution_id):

    execution = Execution.query.get(execution_id)

    if not execution:
        return jsonify({"error": "Execution not found"}), 404

    # For now: just re-run whole workflow
    result = execute_workflow(
        execution.workflow_id,
        execution.data,
        execution.triggered_by
    )

    return jsonify({
        "message": "Execution retried",
        "new_execution": result
    })