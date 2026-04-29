from omega_v4.upload.youtube_client import analytics_service


def fetch_metrics(video_id):

    yt = analytics_service()

    response = yt.reports().query(
        ids="channel==MINE",
        metrics="views,estimatedMinutesWatched,averageViewDuration",
        dimensions="video",
        filters=f"video=={video_id}",
        startDate="2024-01-01",
        endDate="2026-12-31"
    ).execute()

    try:
        row = response["rows"][0]

        return {
            "views": row[1],
            "watch_time": row[2],
            "retention": row[3] if len(row) > 3 else 0.5
        }

    except:
        return {
            "views": 0,
            "watch_time": 0,
            "retention": 0
        }
