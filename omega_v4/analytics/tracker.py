import json
import time

DB = "omega_v4/data/upload_log.json"


# ---------------------------
# 🔗 STORE REAL YOUTUBE LINKS
# ---------------------------
def log_upload(title, video_id):

    try:
        data = json.load(open(DB))
    except:
        data = {"uploads": []}

    youtube_url = f"https://www.youtube.com/watch?v={video_id}"

    data["uploads"].append({
        "title": title,
        "video_id": video_id,
        "url": youtube_url,
        "timestamp": time.time(),
        "metrics": None
    })

    json.dump(data, open(DB, "w"), indent=2)

    print("🔗 tracked:", youtube_url)
