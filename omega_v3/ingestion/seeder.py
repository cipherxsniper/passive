import redis, json
from omega_v3.intelligence.viral_score import score_post

r = redis.Redis(host="localhost", port=6379, decode_responses=True)
QUEUE = "omega_jobs"

def seed_jobs(posts):
    for post in posts:

        score = score_post(post)

        # only keep high potential content
        if score < 0.45:
            print("🧹 filtered:", post["title"], "score:", score)
            continue

        job = {
            "title": post["title"],
            "score": score
        }

        r.lpush(QUEUE, json.dumps(job))
        print("🔥 queued:", job["title"], "score:", score)
