
import random

def build_script(topic):

    hooks = [
        f"You won't believe this about {topic}",
        f"This is what nobody tells you about {topic}",
        f"The truth about {topic} is shocking"
    ]

    bodies = [
        f"Here’s what’s happening with {topic} right now...",
        f"Experts are reacting to {topic}...",
        f"This is going viral because of {topic}..."
    ]

    return {
        "hook": random.choice(hooks),
        "body": random.choice(bodies),
        "retention_hook": "Wait until the end...",
        "cta": "Follow for more viral content"
    }
