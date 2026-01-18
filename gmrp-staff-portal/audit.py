from datetime import datetime

def log_action(user, action):
    with open("audit.log", "a") as f:
        f.write(f"{datetime.utcnow()} | {user} | {action}\n")
