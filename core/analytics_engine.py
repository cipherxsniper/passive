import json

def update_performance(video_id, views, watch_time):
    try:
        with open("memory/performance.json") as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "id": video_id,
        "views": views,
        "watch_time": watch_time
    })

    with open("memory/performance.json", "w") as f:
        json.dump(data, f, indent=2)
