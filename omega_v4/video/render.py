import subprocess
import os

from omega_v4.video.assets.selector import select_stock_clip


def render_video(title, output="video.mp4"):

    os.makedirs("omega_v4/output", exist_ok=True)

    clip = select_stock_clip(title)

    output_path = f"omega_v4/output/{output}"

    cmd = [
        "ffmpeg",
        "-y",
        "-i", clip,
        "-vf",
        f"drawtext=text='{title[:50]}':fontcolor=white:fontsize=50:x=50:y=200",
        "-t", "10",
        output_path
    ]

    subprocess.run(cmd)

    print("🎬 rendered:", output_path)

    return output_path
