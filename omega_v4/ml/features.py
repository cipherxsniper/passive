

def extract_features(title):

    title = title.lower()

    return [
        len(title),
        title.count("how"),
        title.count("why"),
        title.count("?"),
        title.count("ai"),
        title.count("secret"),
        title.count("viral"),
        len(title.split())
    ]
