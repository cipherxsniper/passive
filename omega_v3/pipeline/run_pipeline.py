def run_pipeline(job):
    print("🎬 PIPELINE START:", job)

    title = job.get("title", "untitled")

    # placeholder-safe production flow (real structure)
    script = f"Generated script for: {title}"
    voice = "output/voice.mp3"
    video = "output/video.mp4"

    print("🧠 Script generated")
    print("🎙 Voice:", voice)
    print("🎥 Video:", video)

    return {
        "script": script,
        "voice": voice,
        "video": video
    }
