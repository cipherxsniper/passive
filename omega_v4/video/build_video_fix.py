import subprocess
import os
import requests
from omega_v4.video.media_engine import get_stock_video

def download_video(url, path="temp_video.mp4"):
    try:
        r = requests.get(url, timeout=15)
        with open(path, "wb") as f:
            f.write(r.content)
        return path
    except:
        return None

def create_silent_audio(path="temp_audio.mp3", duration=10):
    cmd = [
        "ffmpeg", "-y",
        "-f", "lavfi",
        "-i", "anullsrc=r=44100:cl=stereo",
        "-t", str(duration),
        path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return path

def build_video(script, audio_input, output_path):

    print("🎬 Building video...")

    video_url = get_stock_video("cinematic emotional")
    print("🎬 Using video source:", video_url)

    video_file = download_video(video_url)

    if not video_file:
        print("❌ Video download failed")
        return

    # ALWAYS create valid audio
    audio_file = create_silent_audio()

    cmd = [
        "ffmpeg", "-y",
        "-i", video_file,
        "-i", audio_file,
        "-shortest",
        "-vf", "scale=1080:1920",
        "-c:v", "libx264",
        "-c:a", "aac",
        output_path
    ]

    try:
        subprocess.run(cmd, check=True)
        print("✅ Video built:", output_path)
    except Exception as e:
        print("❌ FFmpeg failed:", e)
