import random

def predict_ctr(title):
    return min(0.9, len(title) / 60 + random.uniform(0.3, 0.6))

def retention_score(script):
    return min(0.9, len(script.split()) / 90 + random.uniform(0.2, 0.5))

def viral_score(title, script):
    ctr = predict_ctr(title)
    retention = retention_score(script)
    return round((ctr + retention) / 2, 3)

def should_upload(score):
    # FIX: allow production flow (cold-start tolerant)
    return score >= 0.30
