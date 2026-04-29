import requests


def safe_get_json(url, headers=None):

    try:
        r = requests.get(url, headers=headers, timeout=10)

        if r.status_code != 200:
            return None

        if not r.text or len(r.text.strip()) == 0:
            return None

        return r.json()

    except Exception as e:

        print("⚠ API fail:", e)
        return None


def reddit_signals():

    url = "https://www.reddit.com/r/popular.json?limit=10"
    headers = {"User-Agent": "Mozilla/5.0 OmegaBot"}

    data = safe_get_json(url, headers)

    if not data:
        return [{"title": "fallback trend: AI shorts growth", "score": 1.0}]

    return [
        {
            "title": p["data"]["title"],
            "score": p["data"].get("ups", 1)
        }
        for p in data["data"]["children"]
    ]


def youtube_signals():

    # safe fallback (no API dependency crash risk)
    return [
        {"title": "AI shorts viral system explained", "score": 0.8},
        {"title": "Why shorts are exploding on YouTube", "score": 0.7}
    ]


def aggregate_signals():

    return reddit_signals() + youtube_signals()
