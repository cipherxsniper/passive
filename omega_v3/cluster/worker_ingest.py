import time
from omega_v3.ingestion.trends import get_trending
from omega_v3.ingestion.seeder import seed_jobs

def run():
    print("🟢 INGEST WORKER ONLINE (REAL TRENDS ENABLED)")

    while True:
        trends = get_trending()

        for t in trends:
            seed_jobs([t])

        time.sleep(60)
