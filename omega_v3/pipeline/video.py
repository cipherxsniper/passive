import os
import subprocess

def assemble_video(script, voice_file):
    os.makedirs("omega_v3/output", exist_ok=True)

    output = "omega_v3/output/final.mp4"

    background = "omega_v3/assets/bg.mp4"

    if not os.path.exists(background):
        raise Exception("Missing background video in assets/bg.mp4")

    cmd = [
        "ffmpeg",
        "-y",
        "-i", background,
        "-i", voice_file,
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        output
    ]

    subprocess.run(cmd, check=True)

    return output
