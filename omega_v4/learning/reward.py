
# 🧠 SIMPLE REWARD MODEL (RL FOUNDATION)

def compute_reward(metrics):

    if not metrics:
        return 0

    views = metrics.get("views", 0)
    likes = metrics.get("likes", 0)
    comments = metrics.get("comments", 0)

    reward = (
        views * 0.001 +
        likes * 0.01 +
        comments * 0.02
    )

    return reward
