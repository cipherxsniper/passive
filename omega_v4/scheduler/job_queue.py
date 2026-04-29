import time
import json
import os

DB = "omega_v4/scheduler/jobs.json"

# ---------------------------
# 🧠 JOB QUEUE (SIMPLE PERSISTENT QUEUE)
# ---------------------------
def load():
    if not os.path.exists(DB):
        return {"jobs": []}
    return json.load(open(DB))

def save(data):
    json.dump(data, open(DB, "w"), indent=2)

def add_job(job):
    data = load()
    data["jobs"].append(job)
    save(data)

def get_jobs():
    return load()["jobs"]

def pop_job():
    data = load()
    if not data["jobs"]:
        return None
    job = data["jobs"].pop(0)
    save(data)
    return job
