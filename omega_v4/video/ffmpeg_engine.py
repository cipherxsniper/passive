import os
import subprocess
import re

# ---------------------------
# 🧠 SAFE TEXT SANITIZER FOR FFMPEG
# ---------------------------
def sanitize(text):

    text = text.replace("'", "")
    text = text.replace("’", "")
    text = text.replace(":", " - ")
    text = re.sub(r'[^a-zA-Z0-9 ,.?!\-]', '', text)

    return text


# ---------------------------
# 🎬 RENDER ENGINE
# ---------------------------
def render_short(title, output="video.mp4"):

    os.makedirs("omega_v4/video/output", exist_ok=True)

    safe_title = sanitize(title)

    output_path = f"omega_v4/video/output/{output}"

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "lavfi",
        "-i", "color=c=black:s=1080x1920:d=10",
        "-vf",
        f"drawtext=text='{safe_title}':fontcolor=white:fontsize=60:x=(w-text_w)/2:y=(h-text_h)/2",
        "-c:v", "libx264",
        "-t", "10",
        output_path
    ]

    subprocess.run(cmd)

    print("🎬 video rendered:", output_path)

    return output_path
