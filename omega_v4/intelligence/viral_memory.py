import json
import os

MEMORY_PATH = "memory/viral_memory.json"

def load_memory():
    if not os.path.exists(MEMORY_PATH):
        return []
    with open(MEMORY_PATH, "r") as f:
        return json.load(f)

def save_memory(data):
    os.makedirs("memory", exist_ok=True)
    with open(MEMORY_PATH, "w") as f:
        json.dump(data, f, indent=2)

def store_video(data):
    memory = load_memory()
    memory.append(data)
    save_memory(memory)

def get_top_patterns():

    memory = load_memory()

    if not memory:
        return None

    # sort by score (proxy performance)
    memory.sort(key=lambda x: x.get("score", 0), reverse=True)

    top = memory[:5]

    hooks = [v["title"] for v in top if "title" in v]

    return hooks if hooks else None
