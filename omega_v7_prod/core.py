from omega_v3.pipeline.ingest import get_trending
from omega_v7.studio.produce import produce
from omega_v7_prod.runtime.uploader import safe_upload
from omega_v7_prod.logs.logger import log

def run():
    print("\n🏢 OMEGA v7 PRODUCTION ENGINE START\n")

    posts = get_trending()

    if not posts:
        log("NO_CONTENT")
        return

    post = posts[0]

    log("SELECTED_POST", post["title"])

    try:
        video, script = produce(post)

        result = safe_upload(video, post["title"])

        log("PIPELINE_COMPLETE", result)

    except Exception as e:
        log("PIPELINE_FAILED", str(e))

if __name__ == "__main__":
    run()
