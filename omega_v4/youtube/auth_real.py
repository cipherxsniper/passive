import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN_PATH = "omega_v4/youtube/token.pickle"
CLIENT_SECRET = "client_secret.json"

def get_authenticated_service():

    creds = None

    if os.path.exists(TOKEN_PATH):
        with open(TOKEN_PATH, "rb") as f:
            creds = pickle.load(f)

    if creds and creds.valid:
        return creds

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        return creds

    flow = InstalledAppFlow.from_client_secrets_file(
        CLIENT_SECRET,
        SCOPES
    )

    auth_url, _ = flow.authorization_url(prompt="consent")

    print("\n🔐 OPEN THIS URL:")
    print(auth_url)

    code = input("\n📥 ENTER AUTH CODE: ")

    flow.fetch_token(code=code)
    creds = flow.credentials

    os.makedirs(os.path.dirname(TOKEN_PATH), exist_ok=True)

    with open(TOKEN_PATH, "wb") as f:
        pickle.dump(creds, f)

    print("✅ TOKEN SAVED SUCCESSFULLY")

    return creds
