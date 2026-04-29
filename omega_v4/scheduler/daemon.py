import time
import traceback
import os
import sys

# 🧠 FORCE PROJECT ROOT (CRITICAL FOR NOHUP / CRON / PROD)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
sys.path.append(ROOT)

from omega_v4.trends.engine import get_all_trends
from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video
from omega_v4.intelligence.ctr_retention_model import predict

try:
    from omega_v4.analytics.youtube_metrics import fetch_metrics
    from omega_v4.learning.reward import compute_reward
    HAS_ANALYTICS = True
except:
    HAS_ANALYTICS = False


class OmegaScheduler:

    def __init__(self, interval=1800):
        self.interval = interval
        self.history = set()

    def run_cycle(self):

        print("\n🚀 OMEGA CYCLE START")

        trends = get_all_trends()
        if not trends:
            print("⚠ no trends")
            return

        title = trends[0]["title"]

        if title in self.history:
            print("⏭ duplicate skipped")
            return

        self.history.add(title)

        pred = predict(title, trend_score=0.7)

        print("📊", title)
        print("🧠 CTR:", pred["ctr"])
        print("🧠 retention:", pred["retention"])
        print("🔥 score:", pred["viral_score"])

        if pred["viral_score"] < 0.35:
            print("⚠ skipped")
            return

        video_path = build_short(title)
        video_id = upload_video(title, video_path)

        print("📤 uploaded:", video_id)

        metrics = None
        reward = 0

        if HAS_ANALYTICS:
            try:
                metrics = fetch_metrics(None, video_id)
                reward = compute_reward(metrics)
            except Exception as e:
                print("⚠ analytics error:", e)

        print("📊 metrics:", metrics)
        print("🧠 reward:", reward)

        return reward

    def start(self):

        print("🧠 OMEGA SCHEDULER ONLINE")

        while True:
            try:
                self.run_cycle()
            except Exception:
                print("⚠ crash recovered")
                traceback.print_exc()

            time.sleep(self.interval)


if __name__ == "__main__":
    OmegaScheduler().start()
