import os

def generate_voice(text, out):
    cmd = f'edge-tts --text "{text}" --voice en-US-GuyNeural --write-media {out}'
    os.system(cmd)

    return out
