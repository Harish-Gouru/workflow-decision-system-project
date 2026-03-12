import json

def load_rules():
    with open("config/rules.json") as f:
        return json.load(f)


def evaluate_rules(request):

    rules = load_rules()

    if request.salary < rules["salary_min"]:
        return "REJECT"

    if request.credit_score < rules["credit_score_min"]:
        return "MANUAL_REVIEW"

    if request.amount < rules["max_auto_amount"] and request.credit_score > rules["approval_credit_score"]:
        return "APPROVE"

    return "REVIEW"