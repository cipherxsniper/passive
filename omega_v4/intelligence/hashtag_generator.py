
def generate_hashtags(title):

    base = [
        "#shorts", "#viral", "#ai", "#trending"
    ]

    keywords = title.lower().split()

    dynamic = ["#" + k for k in keywords if len(k) > 4][:5]

    return list(set(base + dynamic))
