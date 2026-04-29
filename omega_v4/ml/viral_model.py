

def predict_viral_score(title, retention_score):

    score = retention_score

    title = title.lower()

    if "?" in title:
        score += 0.1

    if len(title.split()) < 10:
        score += 0.1

    if "ai" in title:
        score += 0.15

    return min(score, 1.0)
