from flask import Blueprint, request, jsonify
from models import Rule
from database import db

rule_bp = Blueprint("rule", __name__)


# -------------------------------
# ADD RULE
# -------------------------------
@rule_bp.route("/steps/<step_id>/rules", methods=["POST"])
def add_rule(step_id):

    data = request.json

    rule = Rule(
        step_id=step_id,
        condition=data.get("condition"),
        next_step_id=data.get("next_step_id"),
        priority=data.get("priority")
    )

    db.session.add(rule)
    db.session.commit()

    return jsonify({
        "message": "Rule added",
        "rule_id": rule.id
    })


# -------------------------------
# GET RULES
# -------------------------------
@rule_bp.route("/steps/<step_id>/rules", methods=["GET"])
def get_rules(step_id):

    rules = Rule.query.filter_by(step_id=step_id).order_by(Rule.priority).all()

    result = []

    for rule in rules:
        result.append({
            "id": rule.id,
            "condition": rule.condition,
            "next_step_id": rule.next_step_id,
            "priority": rule.priority
        })

    return jsonify(result)


# -------------------------------
# UPDATE RULE
# -------------------------------
@rule_bp.route("/rules/<rule_id>", methods=["PUT"])
def update_rule(rule_id):

    rule = Rule.query.get(rule_id)

    if not rule:
        return jsonify({"error": "Rule not found"}), 404

    data = request.json

    rule.condition = data.get("condition", rule.condition)
    rule.next_step_id = data.get("next_step_id", rule.next_step_id)
    rule.priority = data.get("priority", rule.priority)

    db.session.commit()

    return jsonify({"message": "Rule updated"})


# -------------------------------
# DELETE RULE
# -------------------------------
@rule_bp.route("/rules/<rule_id>", methods=["DELETE"])
def delete_rule(rule_id):

    rule = Rule.query.get(rule_id)

    if not rule:
        return jsonify({"error": "Rule not found"}), 404

    db.session.delete(rule)
    db.session.commit()

    return jsonify({"message": "Rule deleted"})