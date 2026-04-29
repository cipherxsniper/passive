import json
import os

DB = "omega_v4/data/learning.json"


def load_samples():

    if not os.path.exists(DB):
        return []

    return json.load(open(DB)).get("samples", [])


def predict(title, trend_score=0.5):

    samples = load_samples()

    # default weights
    w_ctr = 0.6
    w_ret = 0.4

    # ---------------------------
    # LEARNING ADJUSTMENT
    # ---------------------------
    if len(samples) > 5:

        avg_reward = sum(s["reward"] for s in samples[-10:]) / 10

        if avg_reward > 1:
            w_ctr = 0.7
            w_ret = 0.3

        elif avg_reward < 0.5:
            w_ctr = 0.5
            w_ret = 0.5

    # ---------------------------
    # FEATURE SIGNALS
    # ---------------------------
    length = len(title)

    ctr = (trend_score * 0.6) + (0.2 if "?" in title else 0.1)
    retention = (0.5 if length < 60 else 0.3) + trend_score * 0.3

    viral = (ctr * w_ctr) + (retention * w_ret)

    return {
        "ctr": round(ctr, 4),
        "retention": round(retention, 4),
        "viral_score": round(viral, 4)
    }
