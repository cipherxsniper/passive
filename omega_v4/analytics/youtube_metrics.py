# 🧠 REAL ANALYTICS FETCHER (YOUTUBE API HOOK)

def fetch_metrics(youtube_service, video_id):

    request = youtube_service.videos().list(
        part="statistics,contentDetails",
        id=video_id
    )

    response = request.execute()

    if not response["items"]:
        return None

    stats = response["items"][0]["statistics"]

    return {
        "views": int(stats.get("viewCount", 0)),
        "likes": int(stats.get("likeCount", 0)),
        "comments": int(stats.get("commentCount", 0))
    }
