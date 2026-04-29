def route_to_channels(post, channels):
    results = []

    text = (post["title"] + post["text"]).lower()

    for c in channels:
        if c["niche"] in text:
            results.append(c)

    return results if results else channels[:3]
