from omega_v4.trends.engine import get_all_trends
from omega_v4.bandit.engine import run_bandit_cycle

def analytics_mock(video_id):
    # placeholder for YouTube API later
    return {
        "views": 1500,
        "watch_time": 45,
        "retention": 0.52
    }


def run():

    print("\n🧠 OMEGA v4 CORE ONLINE")

    trends = get_all_trends()

    top = trends[0]["title"]

    print("📊 Top trend:", top)

    def analytics_fn(video_id):
        return analytics_mock(video_id)

    chosen, bandit = run_bandit_cycle(top, analytics_fn)

    print("\n🎯 FINAL CHOICE:", chosen)


if __name__ == "__main__":
    run()
