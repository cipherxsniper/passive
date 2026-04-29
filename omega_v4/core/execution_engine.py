from omega_v4.intelligence.signals import aggregate_signals
from omega_v4.intelligence.viral_score import rank_signals
from omega_v4.core.intelligence_gate import evaluate, should_build

from omega_v4.video.render import render_video
from omega_v4.upload.uploader import upload_video


def run_cycle():

    print("\n🧠 OMEGA v2 MEDIA CYCLE")

    signals = aggregate_signals()
    ranked = rank_signals(signals)

    for s in ranked:

        metrics = evaluate(s["title"])

        if should_build(metrics):

            print("✅ approved:", metrics["title"])

            video = render_video(metrics["title"])

            video_id = upload_video(metrics["title"], video)

            url = f"https://youtube.com/watch?v={video_id}"

            print("\n📺 FINAL VIDEO LINK:", url)

            return url

        else:

            print("❌ rejected:", s["title"])


if __name__ == "__main__":
    run_cycle()
