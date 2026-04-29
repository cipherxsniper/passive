import random

def predict_ctr(title):
    score = 0.4
    hooks = ["shocking", "exposed", "secret", "truth", "insane", "why", "how"]
    score += sum(0.07 for h in hooks if h in title.lower())
    if len(title) < 45:
        score += 0.1
    if "?" in title:
        score += 0.05
    return round(min(score, 0.95), 3)


def predict_retention(title):
    base = 0.55
    if len(title) < 40:
        base += 0.12
    if any(w in title.lower() for w in ["you", "this", "why", "how"]):
        base += 0.08
    return round(min(base, 0.95), 3)


def hook_strength(title):
    hooks = ["you won't believe", "this is why", "watch till end", "shocking", "exposed"]
    score = sum(0.15 for h in hooks if h in title.lower())
    return round(min(score, 1.0), 3)


def should_reject(title):
    ctr = predict_ctr(title)
    retention = predict_retention(title)
    hook = hook_strength(title)

    score = (ctr * 0.5) + (retention * 0.3) + (hook * 0.2)

    # 🔥 CHANGED THRESHOLD (MORE VIRAL OUTPUT)
    if score < 0.38:
        return True, score

    return False, score


def generate_title(topic):
    templates = [
        f"Shocking truth about {topic}",
        f"Why nobody talks about {topic}",
        f"This will change how you see {topic}",
        f"The secret behind {topic}",
        f"You won't believe this about {topic}"
    ]
    return random.choice(templates)


def generate_hashtags(topic):
    base = ["#viral", "#shorts", "#trending", "#fyp", "#ai"]
    topic_tags = ["#" + w.replace(" ", "") for w in topic.lower().split()[:3]]
    return base + topic_tags
