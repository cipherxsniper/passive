import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

def ask_llm(prompt, model="llama3"):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)
    return r.json()["response"]
