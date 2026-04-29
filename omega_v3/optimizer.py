def optimize(title, metrics):
    if metrics["retention"] < 0.3:
        return "You need to see this..."
    if metrics["views"] < 1000:
        return "Most people miss this..."
    return title
