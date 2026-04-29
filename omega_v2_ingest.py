import requests
import feedparser
import random

# =========================
# 🧠 REDDIT API (PRIMARY)
# =========================
def reddit_api():
    try:
        import os
        import requests

        client_id = os.getenv("REDDIT_CLIENT_ID")
        client_secret = os.getenv("REDDIT_CLIENT_SECRET")

        if not client_id or not client_secret:
            return None

        auth = requests.auth.HTTPBasicAuth(client_id, client_secret)

        r = requests.post(
            "https://www.reddit.com/api/v1/access_token",
            auth=auth,
            data={"grant_type": "client_credentials"},
            headers={"User-Agent": "omega-v2"},
            timeout=5
        )

        if r.status_code != 200:
            return None

        token = r.json().get("access_token")

        headers = {"Authorization": f"bearer {token}", "User-Agent": "omega-v2"}

        data = requests.get(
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
            for x in data["data"]["children"]
        ]

    except:
        return None


# =========================
# 🌐 REDDIT RSS FALLBACK
# =========================
def reddit_rss():
    try:
        feed = feedparser.parse("https://www.reddit.com/r/popular/.rss")

        posts = []

        for entry in feed.entries[:5]:
            posts.append({
                "title": entry.title,
                "score": 1000,
                "text": entry.summary
            })

        return posts

    except:
        return None


# =========================
# 🧠 MEMORY FALLBACK (STATIC VIRAL PATTERNS)
# =========================
def memory_fallback():
    return [
        {"title": "I was betrayed by someone I trusted", "score": 9000, "text": ""},
        {"title": "Nobody told me this about money", "score": 8500, "text": ""},
        {"title": "This changed how I see life", "score": 8000, "text": ""}
    ]


# =========================
# 🔁 MASTER FAILOVER SYSTEM
# =========================
def get_trending():
    sources = [
        reddit_api,
        reddit_rss,
        memory_fallback
    ]

    for src in sources:
        data = src()
        if data:
            print(f"✅ Using: {src.__name__}")
            return data

    return []


# =========================
# 🧠 VIRAL SCORER (SAME LOGIC YOU BUILT)
# =========================
def score(post):
    text = post["title"].lower()
    s = 0

    if "betrayed" in text: s += 0.2
    if "secret" in text: s += 0.2
    if "money" in text: s += 0.25
    if "job" in text: s += 0.2

    s += min(post["score"] / 50000, 0.3)

    return min(s, 1.0)


# =========================
# 🚀 RUN PIPELINE
# =========================
def run():
    posts = get_trending()

    ranked = sorted(posts, key=score, reverse=True)

    print("\n🔥 TOP VIRAL CANDIDATES:\n")

    for p in ranked[:3]:
        print("-", p["title"], "| score:", score(p))


if __name__ == "__main__":
    run()
