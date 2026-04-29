import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN_PATH = "omega_v4/youtube/auth_state/token.pickle"

def get_youtube_client():

    # 🔥 IF TOKEN EXISTS → NEVER AUTH AGAIN
    if os.path.exists(TOKEN_PATH):
        print("🟢 AUTH LOADED (PERSISTENT SESSION)")
        with open(TOKEN_PATH, "rb") as f:
            creds = pickle.load(f)
        from googleapiclient.discovery import build
        return build("youtube", "v3", credentials=creds)

    # 🚨 ONLY FIRST TIME EXECUTION
    print("\n🔐 FIRST TIME AUTH REQUIRED\n")

    flow = InstalledAppFlow.from_client_secrets_file(
        "client_secret.json",
        SCOPES
    )

    auth_url, _ = flow.authorization_url(
        prompt="consent",
        access_type="offline"
    )

    print("\nOPEN THIS URL:\n")
    print(auth_url)

    code = input("\nPASTE CODE: ")

    flow.fetch_token(code=code)

    creds = flow.credentials

    os.makedirs(os.path.dirname(TOKEN_PATH), exist_ok=True)

    with open(TOKEN_PATH, "wb") as f:
        pickle.dump(creds, f)

    print("\n💾 AUTH SAVED PERMANENTLY\n")

    from googleapiclient.discovery import build
    return build("youtube", "v3", credentials=creds)
