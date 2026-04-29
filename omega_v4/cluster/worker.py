import time

from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video
from omega_v4.ml.feature_engine import build_features
from omega_v4.rl.feedback_loop import process_video, maybe_retrain


# ---------------------------
# 🧠 CHANNEL WORKER
# ---------------------------
class ChannelWorker:

    def __init__(self, channel_id):
        self.channel_id = channel_id

    def run_job(self, job):

        print(f"\n🎬 CHANNEL {self.channel_id} EXECUTING")

        title = job["title"]

        # feature generation
        features = build_features(title, trend_score=job.get("trend", 0.5))

        # video build
        video_path = build_short(title)

        # upload (channel isolated)
        video_id = upload_video(title, video_path)

        print("📤 uploaded:", video_id)

        # learning loop
        reward = process_video(video_id, title, features)

        maybe_retrain()

        print("🧠 reward:", reward)

        return reward
