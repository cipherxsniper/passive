import json
import os

DB = "omega_v4/data/learning.json"


def load():

    if not os.path.exists(DB):
        return {"samples": []}

    return json.load(open(DB))


def save(data):

    os.makedirs(os.path.dirname(DB), exist_ok=True)

    json.dump(data, open(DB, "w"), indent=2)


def add_sample(title, ctr, retention, reward):

    data = load()

    data["samples"].append({
        "title": title,
        "ctr": ctr,
        "retention": retention,
        "reward": reward
    })

    save(data)
