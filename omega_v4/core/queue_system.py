import json
import os

QUEUE_FILE = "memory/upload_queue.json"

def load_queue():
    if not os.path.exists(QUEUE_FILE):
        return []
    return json.load(open(QUEUE_FILE))

def save_queue(queue):
    os.makedirs("memory", exist_ok=True)
    json.dump(queue, open(QUEUE_FILE, "w"), indent=2)

def add_job(video_path, title, score):
    queue = load_queue()

    queue.append({
        "video": video_path,
        "title": title,
        "score": score,
        "status": "pending"
    })

    save_queue(queue)
