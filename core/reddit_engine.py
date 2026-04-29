import requests
import time

def fetch_reddit(sub="askreddit"):
    """
    Bulletproof Reddit fetcher (no auth, no PRAW, no crashes)
    """

    url = f"https://www.reddit.com/r/{sub}/hot.json?limit=10"

    headers = {
        "User-Agent": "Mozilla/5.0 (OmegaViralBot/1.0)"
    }

    try:
        r = requests.get(url, headers=headers, timeout=10)

        # 🧠 safety check BEFORE parsing JSON
        if r.status_code != 200:
            print(f"⚠️ Reddit HTTP error: {r.status_code}")
            return fallback_posts()

        try:
            data = r.json()
        except Exception:
            print("⚠️ Reddit returned non-JSON (blocked or rate limited)")
            return fallback_posts()

        posts = []

        for item in data.get("data", {}).get("children", []):
            p = item.get("data", {})

            posts.append({
                "title": p.get("title", ""),
                "score": p.get("score", 0),
                "text": p.get("selftext", "")
            })

        if not posts:
            return fallback_posts()

        return posts

    except Exception as e:
        print("⚠️ Reddit fetch failed:", e)
        return fallback_posts()


def fallback_posts():
    """
    Guaranteed content so pipeline NEVER stops
    """

    print("🧠 Using fallback viral topics")

    return [
        {
            "title": "Why most people fail before success hits",
            "score": 1000,
            "text": ""
        },
        {
            "title": "The hidden psychology of viral content",
            "score": 900,
            "text": ""
        },
        {
            "title": "What nobody tells you about discipline",
            "score": 850,
            "text": ""
        }
    ]
