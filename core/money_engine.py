import json

# =========================
# 🧠 VIRAL + MONEY SCORING
# =========================
def money_score(post):
    score = 0
    text = (post["title"] + post["text"]).lower()

    # emotional virality
    if "betrayed" in text: score += 0.2
    if "secret" in text: score += 0.15
    if "caught" in text: score += 0.15

    # engagement base
    score += min(post.get("score", 0) / 50000, 0.3)

    # monetization signals
    if "job" in text or "money" in text:
        score += 0.25

    if "relationship" in text:
        score += 0.2

    return min(score, 1.0)


# =========================
# 🎯 STRATEGY ROUTER
# =========================
def choose_strategy(post):
    text = (post["title"] + post["text"]).lower()

    if "cheated" in text or "betrayed" in text:
        return "high_retention_story"

    if "money" in text or "job" in text:
        return "affiliate_funnel"

    if "crazy" in text or "confession" in text:
        return "viral_shorts_push"

    return "general_short"


# =========================
# ✍️ SCRIPT BUILDER
# =========================
def build_script(post, strategy):

    if strategy == "affiliate_funnel":
        hook = "Most people don't realize this..."
    else:
        hook = "This story will shock you..."

    return f"""
{hook}

{post['title']}

{post['text'][:1200]}

Stay until the end, this changes everything.
"""


# =========================
# 📊 REVENUE MEMORY LOOP
# =========================
def update_revenue_memory(video_id, views, revenue):
    try:
        data = json.load(open("memory/performance.json"))
    except:
        data = []

    data.append({
        "id": video_id,
        "views": views,
        "revenue": revenue
    })

    json.dump(data, open("memory/performance.json","w"), indent=2)
