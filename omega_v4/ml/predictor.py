
def predict_ctr(title):
    score = 0.5

    hooks = ["shocking", "crazy", "exposed", "truth", "secret"]
    score += sum(0.08 for h in hooks if h in title.lower())

    return round(min(score, 0.95), 3)


def predict_retention(title):
    base = 0.6

    if len(title) < 40:
        base += 0.1

    if "?" in title:
        base += 0.05

    return round(min(base, 0.95), 3)
