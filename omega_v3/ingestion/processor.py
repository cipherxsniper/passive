def build_content_idea(post):
    text = (post["title"] + post["text"]).lower()

    hook = "You need to hear this"

    if "broke" in text:
        hook = "This is why people stay broke"

    if "burnout" in text:
        hook = "Nobody talks about burnout like this"

    if "money" in text:
        hook = "Most people never understand this about money"

    return {
        "title": post["title"],
        "hook": hook,
        "topic": "auto"
    }
