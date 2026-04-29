
from omega_v4.intelligence.real_trends import get_all_trends
from omega_v4.ml.viral_score import rank_signals
from omega_v4.video.script_engine import build_script
from omega_v4.video.media_engine import get_stock_video
from omega_v4.upload.uploader import upload_video

def run():

    print("🧠 OMEGA PRODUCTION PIPELINE START")

    trends = get_all_trends()
    signals = trends["reddit"]

    ranked = rank_signals(signals)

    top = ranked[0]["title"]

    print("📊 selected topic:", top)

    script = build_script(top)

    video_path = get_stock_video(top)

    video_id = upload_video(script["hook"], video_path)

    url = f"https://youtube.com/watch?v={video_id}"

    print("\n🔗 FINAL VIDEO LINK:", url)

if __name__ == "__main__":
    run()
