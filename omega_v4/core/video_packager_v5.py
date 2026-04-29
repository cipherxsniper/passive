from omega_v4.ai.model_router import run_model

def build_metadata(script, topic):

    title = run_model("fast", f"Create viral YouTube Shorts title from: {script}")

    description = run_model("structured",
        f"Create YouTube description + hashtags for: {script}"
    )

    hashtags = run_model("fast",
        f"Give 10 viral hashtags for: {topic}"
    )

    return {
        "title": title.strip(),
        "description": description.strip(),
        "hashtags": hashtags.strip()
    }
