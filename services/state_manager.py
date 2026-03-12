database = {}

def save_state(request_id, state):
    database[request_id] = state

def get_state(request_id):
    return database.get(request_id)

def request_exists(request_id):
    return request_id in database