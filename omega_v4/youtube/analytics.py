import time


def fetch_metrics(youtube, video_id):

    request = youtube.videos().list(
        part="statistics",
        id=video_id
    )

    response = request.execute()

    items = response.get("items", [])

    if not items:
        return {"views": 0, "likes": 0}

    stats = items[0]["statistics"]

    return {
        "views": int(stats.get("viewCount", 0)),
        "likes": int(stats.get("likeCount", 0)),
        "comments": int(stats.get("commentCount", 0))
    }
