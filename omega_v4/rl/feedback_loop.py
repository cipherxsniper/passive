from omega_v4.rl.state import load, save
from omega_v4.rl.reward import compute_reward


def process_video(video_id, title, metrics):

    data = load()

    reward = compute_reward(metrics)

    data["history"].append({
        "video_id": video_id,
        "title": title,
        "metrics": metrics,
        "reward": reward
    })

    # simple learning: accumulate title preference weights
    weights = data["weights"]

    for word in title.lower().split():

        weights[word] = weights.get(word, 0) + reward

    data["weights"] = weights

    save(data)

    print("🧠 RL reward:", reward)

    return reward


def get_policy_bias():

    data = load()

    return data.get("weights", {})
