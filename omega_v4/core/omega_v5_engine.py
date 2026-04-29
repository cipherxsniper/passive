from omega_v4.core.viral_brain_v5 import generate_script
from omega_v4.core.video_packager_v5 import build_metadata
from omega_v4.youtube.upload_progress import progress_bar

def run(topic):

    print("\n🔥 OMEGA v5 AUTONOMOUS VIRAL BRAIN START\n")

    script, score = generate_script(topic)

    print("\n🧠 FINAL SCRIPT SCORE:", score)

    meta = build_metadata(script, topic)

    print("\n🎬 TITLE:", meta["title"])
    print("\n📄 DESCRIPTION GENERATED")

    # simulate rendering step
    print("\n🎥 Rendering video...")
    progress_bar("Rendering", 3)

    # simulate upload step
    print("\n📤 Uploading to YouTube...")
    progress_bar("Uploading", 5)

    print("\n🔗 VIDEO LIVE (SIMULATED LINK)")
    print("https://youtube.com/watch?v=omega_generated_video")

if __name__ == "__main__":
    run("AI changing the world")
