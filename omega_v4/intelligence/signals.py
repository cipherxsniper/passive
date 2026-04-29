import requests


def reddit_signals():

    try:
        url = "https://www.reddit.com/r/popular.json?limit=10"
        headers = {"User-Agent": "OmegaAI"}

        r = requests.get(url, headers=headers, timeout=10)

        if r.status_code != 200:
            return []

        data = r.json()

        return [
            {
                "title": p["data"]["title"],
                "score": p["data"].get("ups", 1)
            }
            for p in data["data"]["children"]
        ]

    except:
        return []


def youtube_signals():

    # stable fallback (no API dependency crash)
    return [
        {"title": "AI shorts growth strategy explained", "score": 0.9},
        {"title": "Why shorts go viral", "score": 0.8}
    ]


def aggregate_signals():

    signals = reddit_signals() + youtube_signals()

    # safety fallback
    if not signals:
        return [{"title": "default omega trend", "score": 1.0}]

    return signals
