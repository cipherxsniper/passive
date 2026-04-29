import time

# 🧠 CORE MODULES
from omega_v4.trends.engine import get_all_trends
from omega_v4.bandit.engine import run_bandit_cycle
from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video
from omega_v4.rl.feedback_loop import process_video, maybe_retrain
from omega_v4.ml.feature_engine import build_features


# ---------------------------
# 🧠 OMEGA EXECUTION ORCHESTRATOR v2
# ---------------------------
class OmegaOrchestrator:

    def __init__(self, interval=3600):
        self.interval = interval

    def run_cycle(self):

        print("\n🚀 OMEGA ORCHESTRATOR CYCLE START")

        # 1. GET TRENDS
        trends = get_all_trends()
        top = trends[0]["title"]

        print("📊 trend:", top)

        # 2. BANDIT TITLE SELECTION
        def mock_analytics(_):
            return {"views": 0, "watch_time": 0, "retention": 0}

        title, _ = run_bandit_cycle(top, mock_analytics)

        # 3. FEATURE ENGINEERING
        features = build_features(title, trend_score=0.7, topic="ai")

        # 4. VIDEO GENERATION
        video_path = build_short(title)

        # 5. UPLOAD
        video_id = upload_video(title, video_path)

        print("📤 uploaded:", video_id)

        # 6. RL FEEDBACK LOOP
        reward = process_video(video_id, title, features)

        print("🧠 reward:", reward)

        # 7. UPDATE MODEL IF READY
        maybe_retrain()

        print("✅ cycle complete")


    def start(self):

        print("🧠 OMEGA ORCHESTRATOR ONLINE")

        while True:

            try:
                self.run_cycle()

            except Exception as e:
                print("⚠ error:", e)

            print(f"⏳ sleeping {self.interval}s...\n")
            time.sleep(self.interval)


# ---------------------------
# 🚀 ENTRY POINT
# ---------------------------
if __name__ == "__main__":
    OmegaOrchestrator(interval=1800).start()
