import time

from omega_v4.trends.engine import get_all_trends
from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video

from omega_v4.intelligence.ctr_retention_model import predict
from omega_v4.analytics.youtube_metrics import fetch_metrics
from omega_v4.learning.reward import compute_reward
from omega_v4.learning.update import update_model


class OmegaEngine:

    def run_cycle(self, youtube_service=None):

        print("\n🧠 OMEGA SELF-IMPROVING CYCLE")

        trends = get_all_trends()
        title = trends[0]["title"]

        pred = predict(title, trend_score=0.7)

        print("📊 title:", title)
        print("🧠 CTR:", pred["ctr"])
        print("🧠 retention:", pred["retention"])
        print("🔥 score:", pred["viral_score"])

        if pred["viral_score"] < 0.3:
            print("⚠ skipped low-score content")
            return

        video_path = build_short(title)
        video_id = upload_video(title, video_path)

        # ---------------------------
        # 🔗 REAL YOUTUBE LINK OUTPUT
        # ---------------------------
        youtube_url = f"https://www.youtube.com/watch?v={video_id}"
        print("\n🔗 LIVE VIDEO LINK:")
        print(youtube_url)

        metrics = None
        reward = 0

        if youtube_service:

            metrics = fetch_metrics(youtube_service, video_id)
            reward = compute_reward(metrics)

            update_model(title, metrics, reward)

        print("📊 metrics:", metrics)
        print("🧠 reward:", reward)

        return youtube_url


if __name__ == "__main__":
    OmegaEngine().run_cycle()
