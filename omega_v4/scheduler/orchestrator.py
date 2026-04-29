import time
from omega_v4.scheduler.job_queue import add_job, pop_job
from omega_v4.cluster.worker import ChannelWorker
from omega_v4.trends.engine import get_all_trends


# ---------------------------
# 🧠 MULTI-CHANNEL ORCHESTRATOR
# ---------------------------
class OmegaScheduler:

    def __init__(self, channels=3):
        self.channels = [ChannelWorker(i) for i in range(channels)]

    def seed_jobs(self):

        trends = get_all_trends()

        for t in trends[:5]:

            add_job({
                "title": t["title"],
                "trend": 0.7
            })

        print("📦 jobs seeded")

    def run(self):

        print("🧠 OMEGA MULTI-CHANNEL SCHEDULER ONLINE")

        self.seed_jobs()

        while True:

            job = pop_job()

            if not job:
                print("⏳ no jobs - sleeping...")
                time.sleep(10)
                continue

            # round-robin channel selection
            for worker in self.channels:

                try:
                    worker.run_job(job)
                    break

                except Exception as e:
                    print("⚠ worker error:", e)

            time.sleep(2)


if __name__ == "__main__":
    OmegaScheduler(channels=3).run()
