import json
import os

DB = "omega_v4/rl/state.json"


def load():

    if not os.path.exists(DB):
        return {"weights": {}, "history": []}

    return json.load(open(DB))


def save(data):

    json.dump(data, open(DB, "w"), indent=2)
