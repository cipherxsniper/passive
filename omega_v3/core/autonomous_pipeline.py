from omega_v3.scoring.viral_score import rank_candidates
from omega_v3.analytics.youtube_metrics import fetch_video_metrics
import time

def run_pipeline(generate_candidates, upload_fn):

    while True:

        print("\n🧠 OMEGA CYCLE START")

        # 1. Generate content candidates
        candidates = generate_candidates()

        # 2. Score BEFORE upload
        ranked = rank_candidates(candidates)

        best = ranked[0]

        print(f"🔥 Selected: {best['title']} (score {best['score']})")

        # 3. Upload best candidate
        video_id = upload_fn(best["video_path"], best["title"])

        print("📡 Uploaded:", video_id)

        # 4. Wait for real data
        time.sleep(3600)

        # 5. Pull analytics
        metrics = fetch_video_metrics(video_id)

        print("📊 Metrics received:", metrics)

        # 6. Loop continues (learning happens outside)

        print("🔁 Cycle complete\n")

