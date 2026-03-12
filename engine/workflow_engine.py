from engine.rule_engine import evaluate_rules

def run_workflow(request):

    decision = evaluate_rules(request)

    if decision == "APPROVE":
        return "APPROVED"

    if decision == "REJECT":
        return "REJECTED"

    if decision == "MANUAL_REVIEW":
        return "MANUAL REVIEW"

    return "PENDING"