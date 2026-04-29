from omega_core.ingest.trends import get_trending
from omega_core.brain.scorer import score_post
from omega_core.studio.pipeline import build_video
from omega_core.publisher.youtube import upload_video
from omega_core.analytics.memory import log_result

def run():
    print("\n🧠 OMEGA CLEAN PRODUCTION SYSTEM START\n")

    posts = get_trending()
    posts = sorted(posts, key=score_post, reverse=True)

    post = posts[0]

    print("🔥 Selected:", post["title"])

    video = build_video(post)

    upload = upload_video(video, post["title"])

    log_result(upload["id"], post["title"], post["score"] * 10)

    print("\n🚀 CYCLE COMPLETE")

if __name__ == "__main__":
    run()
