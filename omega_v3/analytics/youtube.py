from googleapiclient.discovery import build

def fetch_video_metrics(video_id, creds):
    youtube = build("youtubeAnalytics", "v2", credentials=creds)

    response = youtube.reports().query(
        ids="channel==MINE",
        metrics="views,estimatedMinutesWatched,averageViewDuration",
        dimensions="video",
        filters=f"video=={video_id}",
        startDate="2025-01-01",
        endDate="2026-01-01"
    ).execute()

    return response
