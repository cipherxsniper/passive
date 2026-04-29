import math

def score_post(post):
    title = post["title"].lower()
    text = post["text"].lower()
    score = post["score"]

    emotional_keywords = [
        "betrayed", "cheated", "secret", "lost", "found out",
        "wife", "husband", "friend", "caught", "lie"
    ]

    emotion_boost = sum(1 for w in emotional_keywords if w in title + text)

    length_factor = min(len(text) / 2000, 1)

    viral_score = (
        (math.log(score + 1) / 10)
        + (emotion_boost * 0.15)
        + (length_factor * 0.2)
    )

    return min(viral_score, 1.0)


def rank_posts(posts):
    for p in posts:
        p["viral_score"] = score_post(p)

    return sorted(posts, key=lambda x: x["viral_score"], reverse=True)
