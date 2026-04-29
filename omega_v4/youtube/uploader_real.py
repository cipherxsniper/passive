from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from omega_v4.youtube.auth_real import get_authenticated_service

def upload_video(file_path, title, description=""):
    creds = get_authenticated_service()

    youtube = build("youtube", "v3", credentials=creds)

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "categoryId": "22"
            },
            "status": {
                "privacyStatus": "public"
            }
        },
        media_body=MediaFileUpload(file_path)
    )

    response = request.execute()

    video_id = response["id"]
    url = f"https://www.youtube.com/watch?v={video_id}"

    print("✅ REAL UPLOAD COMPLETE")
    print(url)

    return video_id, url
