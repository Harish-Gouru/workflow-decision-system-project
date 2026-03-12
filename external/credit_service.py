import random

def check_credit_service():

    if random.random() < 0.2:
        raise Exception("Credit service failure")

    return True