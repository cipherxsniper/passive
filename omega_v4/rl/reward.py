

def compute_reward(metrics):

    views = metrics.get("views", 0)
    ctr = metrics.get("ctr", 0)
    retention = metrics.get("retention", 0)

    # weighted real-world reward function
    reward = (
        (views * 0.3) +
        (ctr * 1000 * 0.3) +
        (retention * 1000 * 0.4)
    )

    return reward
