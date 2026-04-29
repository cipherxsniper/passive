from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import json

def get_service():
    with open("omega_v3/youtube_creds.json") as f:
        data = json.load(f)

    creds = Credentials(
        token=None,
        refresh_token=data["refresh_token"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=data["client_id"],
        client_secret=data["client_secret"]
    )

    return build("youtubeAnalytics", "v2", credentials=creds)

def fetch_video_metrics(video_id, start_date="2024-01-01", end_date="2026-12-31"):
    yt = get_service()

    response = yt.reports().query(
        ids="channel==MINE",
        metrics="views,estimatedMinutesWatched,averageViewDuration",
        dimensions="video",
        filters=f"video=={video_id}",
        startDate=start_date,
        endDate=end_date
    ).execute()

    return response
