import time
from omega_v3.queue import get_job
from omega_v3.pipeline import run_pipeline

def worker(worker_id):
    print(f"⚙️ Worker {worker_id} online")

    while True:
        job = get_job()

        if job:
            print("🎬 Processing:", job["title"])
            run_pipeline(job)

        time.sleep(1)

if __name__ == "__main__":
    worker("A")
