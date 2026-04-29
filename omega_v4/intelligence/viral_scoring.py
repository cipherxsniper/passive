
# ---------------------------
# 🧠 REAL VIRALITY SCORING ENGINE
# ---------------------------

def rank(signals):

    ranked = []

    for s in signals:

        # base signals
        views = s.get("views", 0)
        likes = s.get("likes", 0)
        upvotes = s.get("upvotes", 0)
        ctr = s.get("ctr", 0)
        retention = s.get("retention", 0)

        # unified engagement signal
        engagement = (
            (views / 10000) +
            (likes / 1000) +
            (upvotes / 500) +
            ctr +
            retention
        )

        score = engagement * 0.6 + s.get("trend_score", 0) * 0.4

        ranked.append((s, score))

    ranked.sort(key=lambda x: x[1], reverse=True)

    return ranked
