import json
import os

QUEUE_FILE = "omega_v7_prod/queue/jobs.json"

def load():
    if not os.path.exists(QUEUE_FILE):
        return []
    return json.load(open(QUEUE_FILE))

def save(data):
    os.makedirs(os.path.dirname(QUEUE_FILE), exist_ok=True)
    json.dump(data, open(QUEUE_FILE, "w"), indent=2)

def add_job(job):
    data = load()
    data.append(job)
    save(data)

def get_next():
    data = load()
    return data.pop(0) if data else None

def clear():
    save([])
