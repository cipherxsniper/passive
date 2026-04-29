import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

QUEUE = "omega_jobs"

def push_job(job):
    r.lpush(QUEUE, json.dumps(job))

def get_job():
    job = r.brpop(QUEUE, timeout=5)
    if job:
        return json.loads(job[1])
    return None
