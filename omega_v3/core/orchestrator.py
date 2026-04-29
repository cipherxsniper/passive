import os
from omega_v3.pipeline.ingest import get_trending
from omega_v3.pipeline.scoring import score_post
from omega_v3.pipeline.script import build_script
from omega_v3.pipeline.voice import generate_voice
from omega_v3.pipeline.video import assemble_video
from omega_v3.pipeline.upload import upload_video

def run():
    print("\n🧠 OMEGA PRODUCTION ENGINE START\n")

    posts = get_trending()
    posts = sorted(posts, key=score_post, reverse=True)

    if not posts:
        print("❌ No content")
        return

    top = posts[0]

    print("🔥 Selected:", top["title"])

    script = build_script(top)

    print("🎙 Generating voice...")
    voice = generate_voice(script)

    print("🎬 Rendering video...")
    video = assemble_video(script, voice)

    print("📱 Uploading...")
    result = upload_video(video, top["title"])

    print("\n🚀 DONE:", result)

if __name__ == "__main__":
    run()
