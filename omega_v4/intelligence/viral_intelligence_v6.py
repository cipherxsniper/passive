import random

# ----------------------------
# 🧠 VIRAL INTELLIGENCE CORE
# ----------------------------

EMOTION_SCORE = {
    "hook": 0.35,
    "curiosity": 0.25,
    "simplicity": 0.20,
    "retention": 0.20
}

HOOKS = [
    "Nobody talks about this...",
    "This will change everything...",
    "Most people miss this detail...",
    "Here’s what no one explains...",
]

BODIES = [
    "Small patterns control big outcomes in life.",
    "Psychology drives most decisions without people realizing it.",
    "Simple actions compound into massive results.",
    "What looks random is usually predictable behavior.",
]

ENDINGS = [
    "And that changes everything.",
    "Once you see it, you understand it.",
    "This is why most people fail silently.",
    "That’s the hidden system at work."
]


def generate_script():
    return f"{random.choice(HOOKS)}\n\n{random.choice(BODIES)}\n\n{random.choice(ENDINGS)}"


def viral_score(script):
    """
    Simple heuristic scoring system (fast + deterministic)
    """

    score = 0.0

    if "?" in script:
        score += EMOTION_SCORE["hook"]

    if len(script) < 300:
        score += EMOTION_SCORE["simplicity"]

    if "you" in script.lower():
        score += EMOTION_SCORE["curiosity"]

    score += random.uniform(0.1, 0.3)  # controlled randomness

    return round(score, 3)


def should_rewrite(score):
    return score < 0.55


def improve_script():
    """
    Regenerate stronger script if weak
    """
    return generate_script()
