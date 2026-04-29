
def score_item(item):
    title = item.get("title", "")
    score = item.get("score", 0)

    viral_keywords = [
        "shocking", "crazy", "caught", "you won't believe",
        "AI", "breaking", "insane", "secret", "exposed"
    ]

    boost = sum(1 for k in viral_keywords if k.lower() in title.lower())

    return score + (boost * 1000)


def rank_signals(signals):
    return sorted(signals, key=score_item, reverse=True)
