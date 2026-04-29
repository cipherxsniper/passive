from omega_v4.core.safe_api import safe_json


def fetch_video_metrics(api_key, video_id):

    url = "https://www.googleapis.com/youtube/v3/videos"

    params = {
        "part": "statistics",
        "id": video_id,
        "key": api_key
    }

    data = safe_json(url, params=params)

    if not data:
        return {
            "views": 0,
            "likes": 0,
            "ctr": 0,
            "retention": 0
        }

    try:

        stats = data["items"][0]["statistics"]

        views = int(stats.get("viewCount", 0))
        likes = int(stats.get("likeCount", 0))

        ctr = likes / max(views, 1)

        return {
            "views": views,
            "likes": likes,
            "ctr": ctr,
            "retention": min(1.0, views / 1000)
        }

    except:

        return {
            "views": 0,
            "likes": 0,
            "ctr": 0,
            "retention": 0
        }
