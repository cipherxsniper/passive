import time

from omega_v4.youtube.analytics import fetch_metrics


def compute_reward(metrics):

    views = metrics["views"]
    likes = metrics["likes"]
    comments = metrics["comments"]

    return (views * 0.6) + (likes * 10) + (comments * 20)


def track_video(youtube, video_id):

    print("⏳ waiting for engagement...")

    time.sleep(60)  # initial delay

    metrics = fetch_metrics(youtube, video_id)

    reward = compute_reward(metrics)

    print("📊 metrics:", metrics)
    print("🧠 reward:", reward)

    return reward
