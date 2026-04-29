import numpy as np


def predict_retention(title):

    title = title.lower()

    hook_strength = 0.5

    if "how" in title:
        hook_strength += 0.2

    if "why" in title:
        hook_strength += 0.2

    if "secret" in title:
        hook_strength += 0.15

    if len(title) < 60:
        hook_strength += 0.1

    # simulated retention curve (real systems replace this with trained model)
    curve = [
        1.0,
        hook_strength,
        hook_strength * 0.8,
        hook_strength * 0.6,
        hook_strength * 0.5
    ]

    avg_retention = sum(curve) / len(curve)

    return {
        "curve": curve,
        "score": avg_retention
    }
