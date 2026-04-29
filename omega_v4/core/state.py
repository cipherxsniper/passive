import json
import os

FILE = "omega_v4/core/state.json"

def load_state():
    if not os.path.exists(FILE):
        return {"videos": []}

    with open(FILE, "r") as f:
        return json.load(f)


def save_state(state):
    with open(FILE, "w") as f:
        json.dump(state, f, indent=2)


def add_video(video_id, title, predicted_score):
    state = load_state()

    state["videos"].append({
        "video_id": video_id,
        "title": title,
        "predicted_score": predicted_score,
        "status": "uploaded"
    })

    save_state(state)
