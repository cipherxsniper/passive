
from omega_v4.intelligence.real_trends import get_all_trends
from omega_v4.ml.viral_score import rank_signals
from omega_v4.ml.viral_intelligence_v3 import *
from omega_v4.video.media_engine import get_stock_video
from omega_v4.video.voice_engine import generate_voice
from omega_v4.video.composer import render_video
from omega_v4.video.thumbnail import create_thumbnail
from omega_v4.upload.uploader import upload_video


def run():

    print("\n🔥 OMEGA VIRAL INTELLIGENCE v3 START\n")

    trends = get_all_trends()
    ranked = rank_signals(trends["reddit"])

    topic = ranked[0]["title"]

    print("📊 TOPIC:", topic)

    title = generate_title(topic)

    # 🧠 PRE-FLIGHT SCORING (IMPORTANT)
    reject, score = should_reject(title)

    print("🧠 VIRAL SCORE:", score)

    if reject:
        print("❌ REJECTED BEFORE RENDER (low viral probability)")
        return

    print("✅ APPROVED FOR PRODUCTION")

    video = get_stock_video(topic)
    voice = generate_voice(title + ". " + topic)

    final = render_video(video, voice, title)

    thumb = create_thumbnail(title)

    hashtags = generate_hashtags(topic)

    print("\n🏷 HASHTAGS:", " ".join(hashtags))

    video_id = upload_video(title, final)

    url = f"https://youtube.com/watch?v={video_id}"

    print("\n🔗 FINAL VIDEO URL:", url)


if __name__ == "__main__":
    run()

