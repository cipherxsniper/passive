import time
from omega_v4.ai.model_router import run_model
from omega_v4.ml.viral_intelligence_v3 import should_reject

# -----------------------------
# 🧠 SCRIPT GENERATOR (QUALITY LOOP)
# -----------------------------

def generate_script(topic, max_retries=3):

    attempt = 0
    best = None

    while attempt < max_retries:

        prompt = f"""
        Create a HIGH retention YouTube Shorts script.

        Topic: {topic}

        Requirements:
        - strong 2 second hook
        - emotional trigger (curiosity, shock, or nostalgia)
        - simple pacing
        - max 60 seconds spoken content
        """

        script = run_model("brain", prompt)

        reject, score = should_reject(script)

        print(f"🧠 Attempt {attempt+1} | score={score}")

        if not reject:
            return script, score

        # 🔁 rewrite instead of discarding
        prompt = f"""
        Improve this script to make it MORE VIRAL:

        {script}

        Fix:
        - stronger hook
        - more curiosity gap
        - more emotional tension
        """

        best = run_model("brain", prompt)

        attempt += 1
        time.sleep(0.5)

    return best, 0.50
