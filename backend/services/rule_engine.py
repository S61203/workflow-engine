def evaluate_rule(condition, data):
    """
    Evaluate a rule condition against input data
    """

    # DEFAULT rule always returns True
    if condition == "DEFAULT":
        return True

    # Convert operators to Python format
    condition = condition.replace("&&", " and ")
    condition = condition.replace("||", " or ")

    try:
        return eval(condition, {}, data)
    except Exception as e:
        print("Rule evaluation error:", e)
        return False


def get_next_step(rules, data):
    """
    Get next step based on rules and input data
    """

    # Sort rules by priority (lower = higher priority)
    rules = sorted(rules, key=lambda r: r.priority)

    evaluated_results = []

    for rule in rules:

        result = evaluate_rule(rule.condition, data)

        evaluated_results.append({
            "rule": rule.condition,
            "result": result
        })

        if result:
            return rule.next_step_id, evaluated_results

    return None, evaluated_results