import json
import os
import time

DB = "omega_v4/data/ctr_dataset.json"


def load():

    if not os.path.exists(DB):
        return {"data": []}

    return json.load(open(DB))


def save(d):

    json.dump(d, open(DB, "w"), indent=2)


def add_sample(title, ctr, retention, views):

    d = load()

    d["data"].append({
        "title": title,
        "ctr": ctr,
        "retention": retention,
        "views": views,
        "timestamp": time.time()
    })

    save(d)
