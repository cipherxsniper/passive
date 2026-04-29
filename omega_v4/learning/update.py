from omega_v4.learning.memory import add_sample


def update_model(title, metrics, reward):

    if not metrics:
        return

    ctr = metrics.get("views", 0) / 1000
    retention = metrics.get("likes", 0) / 100 if metrics.get("likes") else 0

    add_sample(title, ctr, retention, reward)
