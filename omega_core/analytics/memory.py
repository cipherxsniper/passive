import json
import os

FILE = "omega_core/analytics/data.json"

def log_result(video_id, title, views):
    os.makedirs(os.path.dirname(FILE), exist_ok=True)

    try:
        data = json.load(open(FILE))
    except:
        data = []

    data.append({
        "id": video_id,
        "title": title,
        "views": views
    })

    json.dump(data, open(FILE, "w"), indent=2)

    print("📊 Logged performance")
