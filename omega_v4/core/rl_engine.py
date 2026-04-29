import time

from omega_v4.intelligence.trends import aggregate
from omega_v4.rl.bandit_v3 import BanditV3
from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video
from omega_v4.intelligence.viral_engine import build_hashtags, build_description


class OmegaRL:

    def __init__(self):

        self.bandit = BanditV3()

    def cycle(self):

        print("\n🧠 OMEGA RL CYCLE START")

        trends = aggregate()

        choice = self.bandit.select(trends)

        title = choice["title"]

        print("📊 selected:", title)

        video_path = build_short(title)

        video_id = upload_video(title, video_path)

        url = f"https://youtube.com/watch?v={video_id}"

        print("\n🔗 VIDEO LINK:")
        print(url)

        hashtags = build_hashtags(title)
        description = build_description(title)

        print("\n📢 HASHTAGS:", hashtags)
        print("\n📝 DESCRIPTION:", description)

        # fake reward hook (replace with real analytics later)
        reward = choice["score"] / 10

        self.bandit.update(title, reward)

        print("🧠 updated reward:", reward)


    def start(self):

        while True:

            try:
                self.cycle()

            except Exception as e:
                print("⚠ error:", e)

            time.sleep(1800)


if __name__ == "__main__":
    OmegaRL().start()
