import subprocess
import os

def create_thumbnail(title, video_path="omega_v4/output/final.mp4",
                     out="omega_v4/output/thumb.jpg"):

    os.makedirs("omega_v4/output", exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-ss", "00:00:01",
        "-vframes", "1",
        out
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print("🖼 thumbnail created:", out)
    return out
