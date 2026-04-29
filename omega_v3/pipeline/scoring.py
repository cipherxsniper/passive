def score_post(post):
    text = (post["title"] + post.get("text","")).lower()

    score = 0

    if "betrayed" in text: score += 0.3
    if "secret" in text: score += 0.2
    if "money" in text: score += 0.25
    if "job" in text: score += 0.2

    score += min(post["score"] / 50000, 0.3)

    return min(score, 1.0)
