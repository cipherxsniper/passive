from omega_v4.ai.safe_llm import run_model

def build_script(post):
    """
    Stable script generator (no response parsing bugs)
    """

    prompt = f"""
    Turn this into a viral YouTube Shorts script:

    Title: {post.get('title','')}

    Requirements:
    - strong hook in first 2 seconds
    - emotional tension
    - simple spoken narration
    - 30–60 seconds max
    """

    script = run_model(prompt)

    # 🧠 HARD SAFETY CHECK
    if not script:
        return ""

    return script.strip()
