# Workflow Decision System

## Overview

This project implements a configurable workflow decision platform that processes incoming requests, evaluates business rules, executes workflow stages, maintains state, records audit logs, and handles failures.

The system is designed to simulate real-world business workflows such as:

* Loan approval workflow
* Vendor approval workflow
* Claim processing workflow
* Employee onboarding workflow
* Document verification workflow

The system is modular and configurable so that rules and workflow behavior can be changed without modifying the core code.

---

## Features

* Input validation using schema validation
* Configurable rule engine
* Workflow execution
* State management
* Audit logging with timestamps
* External dependency simulation
* Retry mechanism for dependency failures
* Duplicate request protection (idempotency)
* Configurable rules via JSON
* Unit tests for rule evaluation

---

## Project Structure

```
workflow-decision-system
│
├── app.py
├── architecture.md
├── README.md
│
├── config
│   └── rules.json
│
├── engine
│   ├── rule_engine.py
│   └── workflow_engine.py
│
├── services
│   ├── validator.py
│   ├── state_manager.py
│   └── audit_logger.py
│
├── external
│   └── credit_service.py
│
└── tests
    └── test_system.py
```

---

## Installation

Install dependencies:

```
pip install pydantic
```

---

## Running the Application

Run the system:

```
python app.py
```

Example Output:

```
FINAL DECISION: APPROVED

AUDIT LOGS
2026-03-12 Request received
2026-03-12 Credit service check passed
2026-03-12 Decision: APPROVED
```

---

## Configuration

Rules are stored in:

```
config/rules.json
```

Example configuration:

```
{
  "salary_min": 20000,
  "credit_score_min": 600,
  "approval_credit_score": 700,
  "max_auto_amount": 100000
}
```

These values can be modified without changing the application code.

---

## Failure Handling

The system handles:

* External service failures
* Retry attempts
* Duplicate requests
* Invalid inputs

---

## Testing

Run tests using:

```
python -m pytest
```

---

## Decision Explanation Example

Input Request:

```
salary = 60000
credit_score = 720
amount = 50000
```

Rules Triggered:

* Salary check passed
* Credit score check passed
* Amount threshold passed

Decision:

```
APPROVED
```

Audit Logs provide full traceability of system decisions.

---

## Future Improvements

* REST API using Flask
* Database integration
* Workflow configuration files
* Distributed logging
* Scalable microservice architecture
