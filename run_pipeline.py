from core.reddit_engine import fetch_reddit
from omega_v4.intelligence.viral_intelligence_v6 import generate_script
from omega_v4.intelligence.viral_optimizer_v7 import viral_score, should_upload
from omega_v4.core.queue_system import add_job
from omega_v4.youtube.uploader_v7 import upload_video
from omega_v4.video.build_video_fix import build_video

import random

print("\n🔥 OMEGA v7 FULL CONTENT SYSTEM START\n")

posts = fetch_reddit()

for i in range(5):

    script = generate_script()
    title = script.split("\n")[0][:80]

    score = viral_score(title, script)

    print(f"\n📊 Score: {score}")

    if not should_upload(score):
        print("❌ Rejected by viral gate")
        continue

    audio = f"media/audio/audio_{i}.mp3"
    video = f"media/output/video_{i}.mp4"

    build_video(audio, None, video)

    add_job(video, title, score)

    upload_video(video, title)

print("\n🏁 OMEGA V7 COMPLETE")
