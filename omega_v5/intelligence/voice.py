import os


def generate_voice(text, output="voice.mp3"):

    path = f"omega_v5/output/{output}"
    os.makedirs("omega_v5/output", exist_ok=True)

    # Termux-safe TTS fallback (no external API required)
    os.system(f'termux-tts-speak "{text}"')

    print("🔊 voice generated (system TTS played)")
    return path
