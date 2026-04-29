import sys
import os

# 🧠 FORCE PROJECT ROOT INTO PATH (PRODUCTION SAFE)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import time

from omega_v4.trends.engine import get_all_trends
from omega_v4.video.builder import build_short
from omega_v4.upload.uploader import upload_video


def run_once():

    print("\n🚀 OMEGA MILESTONE 1: STARTING PIPELINE")

    trends = get_all_trends()

    if not trends:
        print("⚠ no trends found")
        return

    title = trends[0]["title"]

    print("📊 selected title:", title)

    video_path = build_short(title)

    print("🎬 video created:", video_path)

    video_id = upload_video(title, video_path)

    print("📤 upload result:", video_id)

    if video_id:
        print("\n✅ SUCCESS: VIDEO UPLOADED")
        print("🎯 VIDEO ID:", video_id)
    else:
        print("\n❌ upload failed")


if __name__ == "__main__":
    run_once()
