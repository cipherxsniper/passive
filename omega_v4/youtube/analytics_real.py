from googleapiclient.discovery import build
from omega_v4.youtube.auth_real import get_authenticated_service

def get_video_stats(video_id):
    creds = get_authenticated_service()
    youtube = build("youtube", "v3", credentials=creds)

    response = youtube.videos().list(
        part="statistics",
        id=video_id
    ).execute()

    return response
