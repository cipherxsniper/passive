import time
from omega_v3.ingestion.seeder import seed_jobs

def run():
    print("🧠 Omega ingestion runner online")

    while True:
        try:
            seed_jobs()
            print("🔁 cycle complete")
        except Exception as e:
            print("❌ ingestion error:", e)

        time.sleep(60)

if __name__ == "__main__":
    run()
