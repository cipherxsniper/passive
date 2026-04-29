
from omega_v4.intelligence.signal_aggregator import aggregate
from omega_v4.intelligence.viral_scoring import rank
from omega_v4.intelligence.description_engine import build_description

# ---------------------------
# 🧠 MASTER INTELLIGENCE ENGINE (PRODUCTION)
# ---------------------------

def run_intelligence(youtube, reddit, history):

    signals = aggregate(youtube, reddit, history)

    ranked = rank(signals)

    best = ranked[0][0]
    score = ranked[0][1]

    desc = build_description(best["title"], best["source"])

    return {
        "title": best["title"],
        "source": best["source"],
        "viral_score": score,
        "caption": desc["caption"],
        "hashtags": desc["hashtags"]
    }
