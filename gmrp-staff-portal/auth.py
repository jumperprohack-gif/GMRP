from flask import session, redirect
from functools import wraps

USERS = {
   "SLT": "GMRPisTheBest",
    "CPC": "WeAreTheBestEver",
    "STAFF": "Wearegmrp",
    "JUMPER": "Hjsg1224"
}

def check_login(username, password):
    return USERS.get(username) == password

def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if "user" not in session:
            return redirect("/")
        return f(*args, **kwargs)
    return wrap
