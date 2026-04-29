import json
import os

FILE = "omega_v6/portfolio/channels.json"

def load():
    return json.load(open(FILE))

def save(data):
    json.dump(data, open(FILE, "w"), indent=2)


def update_channel(channel_id, views, revenue):
    data = load()

    for c in data["channels"]:
        if c["id"] == channel_id:
            score = (views * 0.0001) + revenue
            c["performance_score"] = (c["performance_score"] + score) / 2

    save(data)
