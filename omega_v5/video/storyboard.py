def build_storyboard(script):

    return [
        {"time": 0, "text": script["hook"]},
        {"time": 3, "text": script["body"]},
        {"time": 7, "text": script["retention_hook"]},
        {"time": 10, "text": script["cta"]}
    ]
