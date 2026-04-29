import random

TOPICS = [
    "a hidden truth from history",
    "a shocking human survival story",
    "an emotional turning point moment",
    "a forgotten event that changed everything",
    "a real story that feels unbelievable"
]

def build_script(post=None):

    base = random.choice(TOPICS)

    script = f"""
TITLE: {base}

HOOK: This is something most people never hear about.

STORY:
What happened here changed everything.

ENDING:
And nobody saw it coming.
"""

    return script
