from omega_v4.intelligence.signals import aggregate_signals
from omega_v4.intelligence.viral_score import rank_signals

from omega_v4.video.render import render_video

from omega_v4.youtube.auth import get_youtube_client
from omega_v4.youtube.uploader import upload_video
from omega_v4.rl.youtube_loop import track_video


def run_cycle():

    print("\n🧠 OMEGA YOUTUBE LOOP v1")

    youtube = get_youtube_client()

    signals = aggregate_signals()
    ranked = rank_signals(signals)

    title = ranked[0]["title"]

    print("🎯 selected:", title)

    video_path = render_video(title)

    video_id, url = upload_video(youtube, title, video_path)

    print("\n📺 LIVE LINK:", url)

    reward = track_video(youtube, video_id)

    print("🏁 FINAL REWARD:", reward)

    return url


if __name__ == "__main__":
    run_cycle()
