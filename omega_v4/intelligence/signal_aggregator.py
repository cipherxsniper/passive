import time

# ---------------------------
# 🧠 REAL SIGNAL AGGREGATION CORE
# ---------------------------

def aggregate(youtube_trends, reddit_posts, internal_history):

    signals = []

    # ---------------------------
    # 📺 YOUTUBE REAL SIGNALS
    # ---------------------------
    for v in youtube_trends:

        signals.append({
            "title": v.get("title"),
            "source": "youtube",
            "views": v.get("views", 0),
            "likes": v.get("likes", 0),
            "trend_score": min(v.get("views", 0) / 100000, 1.0),
            "timestamp": time.time()
        })

    # ---------------------------
    # 📡 REDDIT REAL SIGNALS
    # ---------------------------
    for r in reddit_posts:

        signals.append({
            "title": r.get("title"),
            "source": "reddit",
            "upvotes": r.get("upvotes", 0),
            "comments": r.get("comments", 0),
            "trend_score": min(r.get("upvotes", 0) / 5000, 1.0),
            "timestamp": time.time()
        })

    # ---------------------------
    # 🧠 INTERNAL PERFORMANCE SIGNALS
    # ---------------------------
    for h in internal_history:

        signals.append({
            "title": h["title"],
            "source": "internal",
            "ctr": h.get("ctr", 0),
            "retention": h.get("retention", 0),
            "trend_score": (h.get("ctr", 0) + h.get("retention", 0)) / 2,
            "timestamp": h.get("timestamp", time.time())
        })

    return signals
