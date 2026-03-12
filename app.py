# from services.validator import RequestModel
# from engine.workflow_engine import run_workflow
# from services.state_manager import save_state, request_exists
# from services.audit_logger import log, get_logs
# from external.credit_service import check_credit_service


# request_data = {}

# request_data["id"] = input("Enter request ID: ")
# request_data["type"] = input("Enter request type: ")
# request_data["amount"] = float(input("Enter amount: "))
# request_data["salary"] = float(input("Enter salary: "))
# request_data["credit_score"] = int(input("Enter credit score: "))


# def retry_credit_check(max_retries=3):

#     for i in range(max_retries):

#         try:
#             check_credit_service()
#             return True

#         except Exception as e:
#             print("Retry attempt", i+1)

#     raise Exception("Credit service failed")


# request_data = {
#     "id": "REQ001",
#     "type": "loan",
#     "amount": 50000,
#     "salary": 60000,
#     "credit_score": 720
# }


# request = RequestModel(**request_data)


# if request_exists(request.id):

#     print("Duplicate request detected")

#     exit()


# log("Request received")


# try:

#     retry_credit_check()

#     log("Credit service check passed")

# except Exception as e:

#     log(str(e))

#     print("External dependency failed")

#     exit()


# decision = run_workflow(request)

# save_state(request.id, decision)

# log(f"Decision: {decision}")


# print("\nFINAL DECISION:", decision)

# print("\nAUDIT LOGS")

# for entry in get_logs():

#     print(entry)
    
    
from flask import Flask, request, jsonify

from services.validator import RequestModel
from engine.workflow_engine import run_workflow
from services.state_manager import save_state, request_exists
from services.audit_logger import log, get_logs
from external.credit_service import check_credit_service


app = Flask(__name__)


def retry_credit_check(max_retries=3):

    for i in range(max_retries):

        try:
            check_credit_service()
            return True

        except Exception:
            print("Retry attempt", i+1)

    raise Exception("Credit service failed")


@app.route("/")
def home():

    return "Workflow Decision System API Running"


@app.route("/process_request", methods=["POST"])
def process_request():

    data = request.json

    try:
        request_obj = RequestModel(**data)

    except Exception as e:
        return jsonify({"error": str(e)}), 400


    if request_exists(request_obj.id):

        return jsonify({"message": "Duplicate request detected"})


    log("Request received")


    try:

        retry_credit_check()

        log("Credit service check passed")

    except Exception as e:

        log(str(e))

        return jsonify({"error": "External dependency failed"}), 500


    decision = run_workflow(request_obj)

    save_state(request_obj.id, decision)

    log(f"Decision: {decision}")


    response = {
        "request_id": request_obj.id,
        "decision": decision,
        "audit_logs": get_logs()
    }

    return jsonify(response)


if __name__ == "__main__":

    app.run(debug=True)