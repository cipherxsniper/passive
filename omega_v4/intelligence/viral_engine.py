

def build_hashtags(title):

    base = ["#shorts", "#viral", "#ai", "#trending"]

    words = title.lower().split()[:3]

    return base + [f"#{w}" for w in words]


def build_description(title):

    return f"""
🔥 {title}

This video explores a trending topic powered by Omega AI Shorts.

#AI #Shorts #ViralContent
"""
