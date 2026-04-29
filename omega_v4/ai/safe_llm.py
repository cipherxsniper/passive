import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

def run_model(prompt, model="llama3.2:1b"):
    try:
        r = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        data = r.json()

        # 🧠 SAFE EXTRACTION (fixes your crash)
        if isinstance(data, dict):
            if "response" in data:
                return data["response"]

            if "error" in data:
                print("⚠️ Ollama error:", data["error"])
                return ""

        print("⚠️ Unexpected Ollama format:", data)
        return ""

    except Exception as e:
        print("⚠️ LLM crash fallback:", e)
        return ""
