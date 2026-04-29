def score_post(post):
    text = post["title"].lower()

    score = 0

    if "betrayed" in text:
        score += 0.4
    if "money" in text:
        score += 0.5
    if "secret" in text:
        score += 0.3

    score += post["score"] / 50000

    return min(score, 1.0)
