import os
import requests

def upload_video(video_path, title):
    token = os.getenv("YOUTUBE_REFRESH_TOKEN")

    if not token:
        raise Exception("Missing YouTube refresh token")

    print("📱 Uploading to YouTube:", title)

    # NOTE: simplified structure (real version uses resumable upload)
    return {
        "status": "queued",
        "title": title
    }
