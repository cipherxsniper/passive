

def select_stock_clip(title):

    title = title.lower()

    if "cat" in title:
        return "stock/cat.mp4"

    if "ai" in title:
        return "stock/ai.mp4"

    if "oil" in title or "food" in title:
        return "stock/food.mp4"

    return "stock/default.mp4"
