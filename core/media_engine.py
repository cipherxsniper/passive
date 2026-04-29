import os
import requests

PEXELS_API = "YOUR_PEXELS_KEY"

def fetch_stock(query="dramatic"):
    headers = {"Authorization": PEXELS_API}

    r = requests.get(
        f"https://api.pexels.com/videos/search?query={query}&per_page=5",
        headers=headers
    )

    data = r.json()
    videos = data.get("videos", [])

    urls = []
    for v in videos:
        urls.append(v["video_files"][0]["link"])

    return urls


def build_video(audio, stock_video, output):
    cmd = f"""
ffmpeg -y \
-i {stock_video} \
-i {audio} \
-shortest \
-vf "scale=1080:1920" \
{output}
"""
    os.system(cmd)
