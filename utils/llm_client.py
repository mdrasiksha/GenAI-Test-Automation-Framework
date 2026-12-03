
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def ask_ollama(prompt):

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
