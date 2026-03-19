from models import Workflow, Step, Rule, Execution, ExecutionLog
from database import db
from services.rule_engine import get_next_step
from datetime import datetime


def execute_workflow(workflow_id, input_data, user_id=None):
    """
    Runs a workflow from start to end
    """

    # Get workflow
    workflow = Workflow.query.get(workflow_id)

    if not workflow:
        return {"error": "Workflow not found"}

    # Create execution record
    execution = Execution(
        workflow_id=workflow.id,
        workflow_version=workflow.version,
        status="in_progress",
        data=input_data,
        current_step_id=workflow.start_step_id,
        triggered_by=user_id
    )

    db.session.add(execution)
    db.session.commit()

    current_step_id = workflow.start_step_id

    # Loop through steps
    while current_step_id:

        step = Step.query.get(current_step_id)

        if not step:
            break

        start_time = datetime.utcnow()

        # Get rules for this step
        rules = Rule.query.filter_by(step_id=step.id).all()

        # Evaluate rules
        next_step_id, evaluated_rules = get_next_step(rules, input_data)

        end_time = datetime.utcnow()

        # Create log
        log = ExecutionLog(
            execution_id=execution.id,
            step_name=step.name,
            step_type=step.step_type,
            evaluated_rules=evaluated_rules,
            selected_next_step=next_step_id,
            status="completed",
            started_at=start_time,
            ended_at=end_time
        )

        db.session.add(log)
        db.session.commit()

        # Move to next step
        current_step_id = next_step_id

        execution.current_step_id = current_step_id
        db.session.commit()

    # Mark execution completed
    execution.status = "completed"
    execution.ended_at = datetime.utcnow()

    db.session.commit()

    return {
        "message": "Workflow executed successfully",
        "execution_id": execution.id
    }