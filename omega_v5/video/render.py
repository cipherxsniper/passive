import subprocess
import os


def render_video(title, script_text):

    os.makedirs("omega_v5/output", exist_ok=True)

    output = "omega_v5/output/video.mp4"

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", "color=c=black:s=1080x1920:d=10",
        "-vf",
        f"drawtext=text='{title[:40]}':fontcolor=white:fontsize=50:x=50:y=300",
        output
    ]

    subprocess.run(cmd)

    print("🎬 VIDEO READY:", output)

    return output
