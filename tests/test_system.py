from engine.rule_engine import evaluate_rules

class Dummy:
    pass


def test_approve():

    r = Dummy()
    r.salary = 60000
    r.credit_score = 750
    r.amount = 50000

    assert evaluate_rules(r) == "APPROVE"


def test_reject():

    r = Dummy()
    r.salary = 10000
    r.credit_score = 700
    r.amount = 30000

    assert evaluate_rules(r) == "REJECT"


def test_manual_review():

    r = Dummy()
    r.salary = 50000
    r.credit_score = 550
    r.amount = 20000

    assert evaluate_rules(r) == "MANUAL_REVIEW"