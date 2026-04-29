

def score_signal(signal):

    title = signal["title"].lower()
    score = signal["score"]

    boost = 1.0

    # short-form friendly boosts
    if len(title) < 80:
        boost += 0.3

    if "ai" in title or "why" in title:
        boost += 0.5

    if "how" in title:
        boost += 0.4

    # meme / curiosity boost
    if "what" in title or "?" in title:
        boost += 0.2

    # penalty for political/news noise
    if "trump" in title or "fox" in title:
        boost -= 0.5

    return score * boost


def rank_signals(signals):

    ranked = sorted(
        signals,
        key=lambda x: score_signal(x),
        reverse=True
    )

    return ranked
