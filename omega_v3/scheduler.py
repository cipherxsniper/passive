from omega_v3.queue import push_job

def schedule_batch(posts):
    for p in posts:
        push_job({
            "title": p["title"],
            "topic": p["topic"]
        })

    print("📦 Batch scheduled")
