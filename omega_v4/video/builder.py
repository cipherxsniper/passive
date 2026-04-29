
from omega_v4.video.ffmpeg_engine import render_short
from omega_v4.video.script_engine import generate_script

def build_short(title):

    script = generate_script(title)

    full_text = f"{script['hook']}"

    video_path = render_short(full_text)

    return video_path
