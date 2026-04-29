import json
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


def get_creds():

    with open("oauth.json", "r") as f:
        data = json.load(f)

    return Credentials(
        token=None,
        refresh_token=data["refresh_token"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=data["client_id"],
        client_secret=data["client_secret"]
    )


def youtube_service():
    creds = get_creds()
    return build("youtube", "v3", credentials=creds)


def analytics_service():
    creds = get_creds()
    return build("youtubeAnalytics", "v2", credentials=creds)
