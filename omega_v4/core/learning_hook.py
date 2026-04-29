from omega_v4.intelligence.viral_memory import store_video

def learn_from_upload(item):

    data = {
        "title": item["title"],
        "score": item["score"],
        "url": item.get("url", "")
    }

    store_video(data)

    print("🧠 Learned from video:", item["title"])
