def script_gen(inputs):
    return {"script": inputs["seed"]}

def tts(inputs):
    return {"audio_path": "temp_audio.mp3"}

def video_build(inputs):
    return {"video_path": "media/output/final.mp4"}

def youtube_upload(inputs):
    return {"status": "uploaded"}
