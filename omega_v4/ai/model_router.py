import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODELS = {
    "brain": "llama3.2:latest",
    "fast": "llama3.2:1b",
    "structured": "qwen2.5:1.5b",
    "fallback": "tinyllama:latest"
}

def run_model(model_key, prompt):
    model = MODELS.get(model_key, MODELS["brain"])

    try:
        r = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        return r.json().get("response", "")
    except Exception as e:
        print("⚠️ model error:", e)
        return ""
