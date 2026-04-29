from omega_v4.bandit.bandit import MultiArmedBandit
from omega_v4.bandit.title_generator import generate_titles
from omega_v4.bandit.reward import compute_reward

def run_bandit_cycle(base_title, analytics_fn):

    titles = generate_titles(base_title)

    bandit = MultiArmedBandit(titles)

    chosen = bandit.select_arm()

    print("🎯 Selected:", chosen)

    video_id = "demo_video"

    stats = analytics_fn(video_id)

    reward = compute_reward(
        stats["views"],
        stats["watch_time"],
        stats["retention"]
    )

    bandit.update(chosen, reward)

    print("🧠 Bandit updated:", bandit.values)

    return chosen, bandit
