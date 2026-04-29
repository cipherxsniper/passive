import requests

# 🔥 REDDIT (REAL)
def get_reddit_trends():
    url = "https://www.reddit.com/r/all/top.json?limit=15&t=day"
    headers = {"User-agent": "OmegaBot"}

    data = requests.get(url, headers=headers).json()

    return [
        {
            "title": p["data"]["title"],
            "score": p["data"]["score"]
        }
        for p in data["data"]["children"]
    ]


# 🔥 YOUTUBE TRENDING (RSS - NO API KEY)
def get_youtube_trends():
    url = "https://www.youtube.com/feeds/videos.xml?chart=most_popular"
    xml = requests.get(url).text

    # lightweight parse (no bs4 needed)
    titles = []
    for line in xml.split("<title>")[2:]:
        titles.append(line.split("</title>")[0])

    return [{"title": t, "score": 1} for t in titles[:10]]


# 🔥 SIMPLE COMBINED ENGINE
def get_all_trends():
    reddit = get_reddit_trends()
    youtube = get_youtube_trends()

    return {
        "reddit": reddit + youtube,
        "google": []  # disabled intentionally
    }
