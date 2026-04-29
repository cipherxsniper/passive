def compute_reward(views, watch_time, retention):

    reward = (
        (views / 10000) * 0.4 +
        (watch_time / 60) * 0.3 +
        retention * 0.3
    )

    return max(0.0, min(1.0, reward))
