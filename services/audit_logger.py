import datetime

logs = []

def log(message):

    timestamp = datetime.datetime.now().isoformat()

    entry = f"{timestamp} : {message}"

    logs.append(entry)

def get_logs():
    return logs