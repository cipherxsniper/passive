from omega_v3.sources.rss_trends import fetch_rss_trends

def get_trending():
    rss = fetch_rss_trends()

    # normalize into one format
    return [
        {
            "title": item["title"],
            "source": item["source"],
            "score": 1.0  # placeholder weight (real systems learn this later)
        }
        for item in rss
    ]
