
# ---------------------------
# 🧠 REWARD FUNCTION (REAL RL SIGNAL)
# ---------------------------
def compute_reward(metrics):

    ctr = metrics["clicks"] / max(metrics["impressions"], 1)
    retention = metrics["retention"]
    views = metrics["views"]

    # weighted reward (tuned for Shorts growth)
    reward = (
        0.4 * ctr +
        0.4 * retention +
        0.2 * min(views / 10000, 1)
    )

    return reward
