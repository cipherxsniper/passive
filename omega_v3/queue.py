import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def push_job(job):
    r.lpush("omega_jobs", json.dumps(job))

def get_job():
    job = r.brpop("omega_jobs", timeout=5)
    if job:
        return json.loads(job[1])
    return None
