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


def fetch_video_metrics(video_id):

    yt = get_service()

    response = yt.reports().query(
        ids="channel==MINE",
        metrics="views,estimatedMinutesWatched,averageViewDuration",
        dimensions="video",
        filters=f"video=={video_id}",
        startDate="2024-01-01",
        endDate="2026-12-31"
    ).execute()

    return response
