import subprocess
import os

def render_video(video_path, voice_path, title, output="omega_v4/output/final.mp4"):

    os.makedirs("omega_v4/output", exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-i", voice_path,
        "-filter_complex",
        "[0:v]scale=1080:1920,format=yuv420p[v]",
        "-map", "[v]",
        "-map", "1:a",
        "-shortest",
        "-c:v", "libx264",
        "-c:a", "aac",
        output
    ]

    subprocess.run(cmd)

    print("🎬 FINAL VIDEO CREATED:", output)
    return output
