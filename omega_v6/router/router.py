import json

FILE = "omega_v6/portfolio/channels.json"

def load():
    return json.load(open(FILE))

def route_content(post):
    data = load()

    best = sorted(
        data["channels"],
        key=lambda x: x["performance_score"],
        reverse=True
    )

    # send high-value content to best channel
    return best[0]
