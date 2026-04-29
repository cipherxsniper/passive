WEIGHTS = {
    "keyword": 0.25,
    "pattern": 0.20,
    "views": 0.35,
    "trend_overlap": 0.15,
    "recency": 0.05
}

def adjust_weights(error):
    global WEIGHTS

    if error < 0:
        WEIGHTS["pattern"] += 0.01
        WEIGHTS["keyword"] += 0.01

    if error > 0:
        WEIGHTS["views"] += 0.01
        WEIGHTS["trend_overlap"] += 0.01

    for k in WEIGHTS:
        WEIGHTS[k] = max(0.05, min(WEIGHTS[k], 0.6))

    return WEIGHTS
