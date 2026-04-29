import requests

def fetch_reddit_trends(limit=5):
    url = "https://www.reddit.com/r/AskReddit/hot.json?limit=5"
    headers = {"User-agent": "OmegaBot/1.0"}

    r = requests.get(url, headers=headers)
    data = r.json()

    posts = []

    for p in data["data"]["children"]:
        d = p["data"]
        posts.append({
            "title": d["title"],
            "score": d["score"]
        })

    return posts


def get_all_trends():
    reddit = fetch_reddit_trends()

    # fallback simulated YouTube signals (can be replaced later with API)
    youtube = [
        {"title": "Why people are quitting jobs", "score": 1200},
        {"title": "Hidden habits of rich people", "score": 980}
    ]

    combined = reddit + youtube

    return sorted(combined, key=lambda x: x["score"], reverse=True)
