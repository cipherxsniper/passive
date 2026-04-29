import os
import requests

def generate_voice(script, output="omega_v3/output/voice.mp3"):
    api_key = os.getenv("ELEVENLABS_API_KEY")

    if not api_key:
        raise Exception("Missing ELEVENLABS_API_KEY")

    url = "https://api.elevenlabs.io/v1/text-to-speech/pNInz6obpgDQGcFmaJgB"

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "text": script[:2500],
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }

    r = requests.post(url, json=payload, headers=headers)

    os.makedirs("omega_v3/output", exist_ok=True)

    with open(output, "wb") as f:
        f.write(r.content)

    return output
