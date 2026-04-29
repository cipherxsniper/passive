import feedparser
import requests
import os

def reddit_api():
    try:
        auth = requests.auth.HTTPBasicAuth(
            os.getenv("REDDIT_CLIENT_ID"),
            os.getenv("REDDIT_CLIENT_SECRET")
        )

        r = requests.post(
            "https://www.reddit.com/api/v1/access_token",
            auth=auth,
            data={"grant_type": "client_credentials"},
            headers={"User-Agent": "omega-v3"},
            timeout=5
        )

        if r.status_code != 200:
            return None

        token = r.json()["access_token"]

        headers = {
            "Authorization": f"bearer {token}",
            "User-Agent": "omega-v3"
        }

        res = requests.get(
            "https://oauth.reddit.com/r/popular/hot?limit=5",
            headers=headers,
            timeout=5
        ).json()

        return [
            {
                "title": x["data"]["title"],
                "score": x["data"]["score"],
                "text": ""
            }
            for x in res["data"]["children"]
        ]
    except:
        return None


def reddit_rss():
    try:
        feed = feedparser.parse("https://www.reddit.com/r/popular/.rss")
        return [
            {"title": e.title, "score": 1000, "text": e.summary}
            for e in feed.entries[:5]
        ]
    except:
        return None


def memory():
    return [
        {"title": "I was betrayed by someone I trusted", "score": 9000, "text": ""},
        {"title": "Nobody told me this about money", "score": 8500, "text": ""}
    ]


def get_trending():
    for source in [reddit_api, reddit_rss, memory]:
        data = source()
        if data:
            return data
    return []
