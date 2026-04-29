import re

# ---------------------------
# 🧠 REAL HASHTAG + CAPTION ENGINE
# ---------------------------

def build_description(title, source="youtube"):

    # keyword extraction (simple production NLP baseline)
    words = re.findall(r'\w+', title.lower())

    key_tags = []

    for w in words:

        if len(w) > 4:
            key_tags.append("#" + w)

    # platform optimization
    base_caption = f"{title} — watch this before it spreads."

    if source == "reddit":
        base_caption += " (from trending discussions)"

    if source == "youtube":
        base_caption += " #shorts"

    hashtags = " ".join(key_tags[:8])

    return {
        "caption": base_caption,
        "hashtags": hashtags
    }
