
from omega_v4.intelligence.real_trends import get_all_trends
from omega_v4.ml.viral_score import rank_signals
from omega_v4.video.script_engine import build_script
from omega_v4.video.media_engine import get_stock_video
from omega_v4.video.voice_engine import generate_voice
from omega_v4.video.composer import render_video
from omega_v4.video.thumbnail import create_thumbnail
from omega_v4.upload.uploader import upload_video
from omega_v4.ml.predictor import predict_ctr, predict_retention

def run():

    print("\n🔥 OMEGA VIRAL FACTORY v2 START\n")

    trends = get_all_trends()
    signals = trends["reddit"]

    ranked = rank_signals(signals)
    top = ranked[0]["title"]

    print("📊 selected topic:", top)

    script = build_script(top)

    video = get_stock_video(top)
    voice = generate_voice(script["hook"] + ". " + script["body"])

    final_video = render_video(video, voice, script["hook"])

    thumb = create_thumbnail(script["hook"])

    ctr = predict_ctr(script["hook"])
    retention = predict_retention(script["hook"])

    print("\n🧠 CTR:", ctr)
    print("🧠 RETENTION:", retention)

    if ctr < 0.4:
        print("❌ REJECTED (low viral probability)")
        return

    video_id = upload_video(script["hook"], final_video)

    url = f"https://youtube.com/watch?v={video_id}"

    print("\n🔗 UPLOADED VIDEO:", url)

if __name__ == "__main__":
    run()
