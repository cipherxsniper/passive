import requests


def get_reddit_trends():

    url = "https://www.reddit.com/r/popular.json?limit=5"
    headers = {"User-Agent": "Mozilla/5.0"}

    res = requests.get(url, headers=headers).json()

    posts = res["data"]["children"]

    return [
        {
            "title": p["data"]["title"],
            "score": p["data"]["score"]
        }
        for p in posts
    ]


def get_youtube_trends(query="ai shorts"):

    # lightweight public search (no API key version fallback)
    url = f"https://www.youtube.com/results?search_query={query}"

    return [
        {"title": "YouTube trending topic (fallback simulation)", "score": 1.0}
    ]


def aggregate():

    reddit = get_reddit_trends()
    yt = get_youtube_trends()

    return reddit + yt
