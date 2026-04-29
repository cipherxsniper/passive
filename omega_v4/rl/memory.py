import json
import os

DB = "omega_v4/rl/replay_buffer.json"

def load():
    if not os.path.exists(DB):
        return {"samples": []}
    return json.load(open(DB))

def save(data):
    json.dump(data, open(DB, "w"), indent=2)

def store(sample):
    data = load()
    data["samples"].append(sample)
    save(data)
