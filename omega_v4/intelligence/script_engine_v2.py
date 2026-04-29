import random
from omega_v4.intelligence.viral_memory import get_top_patterns

BASE_TOPICS = [
    "a shocking truth nobody talks about",
    "a moment that changed history",
    "a real story that feels impossible",
    "a hidden secret finally revealed",
]

def build_script(post=None):

    learned_hooks = get_top_patterns()

    if learned_hooks:
        hook = random.choice(learned_hooks)
        print("🧠 Using learned viral pattern")
    else:
        hook = random.choice(BASE_TOPICS)

    script = f"""
TITLE: {hook}

HOOK: {hook.upper()}.

STORY:
This situation escalated in a way nobody expected.

ENDING:
And that's what changed everything.
"""

    return script
