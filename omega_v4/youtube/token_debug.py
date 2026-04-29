import os
import pickle

TOKEN_PATH = "omega_v4/youtube/token.pickle"

def debug_token():
    print("\n🔐 OAUTH TOKEN DEBUG")

    if not os.path.exists(TOKEN_PATH):
        print("❌ Token file NOT FOUND")
        return False

    try:
        with open(TOKEN_PATH, "rb") as f:
            token = pickle.load(f)

        print("✅ Token loaded successfully")
        print("🔄 Valid:", getattr(token, "valid", "unknown"))
        print("⏳ Expired:", getattr(token, "expired", "unknown"))

        return True

    except Exception as e:
        print("❌ Token corrupted:", e)
        return False

if __name__ == "__main__":
    debug_token()
