import os

def render(video_bg, audio, output="output/final.mp4"):

    cmd = f"""
ffmpeg -y -loop 1 -i {video_bg} \
-i {audio} \
-c:v libx264 -t 10 -pix_fmt yuv420p \
-c:a aac {output}
"""

    os.system(cmd)

    return output
