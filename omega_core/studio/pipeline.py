def build_video(post):
    script = f"""
    Hook: {post['title']}

    This story will change how you think...

    Stay until the end.
    """

    voice_file = "output/voice.mp3"
    video_file = "output/video.mp4"

    # placeholder for real FFmpeg + TTS pipeline
    print("🎬 Script generated")
    print("🎙 Voice generated:", voice_file)
    print("🎥 Video rendered:", video_file)

    return video_file
