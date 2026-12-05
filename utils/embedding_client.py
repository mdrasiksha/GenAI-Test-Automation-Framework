
import requests

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
OLLAMA_PULL_URL = "http://localhost:11434/api/pull"
EMBEDDING_MODEL = "nomic-embed-text"

def generate_embedding(text):

    payload = {"model": EMBEDDING_MODEL, "input": text}

    response = requests.post(OLLAMA_EMBED_URL, json=payload, timeout=120)
    if response.status_code == 404:
        pull_response = requests.post(
            OLLAMA_PULL_URL,
            json={"model": EMBEDDING_MODEL, "stream": False},
            timeout=300,
        )
        pull_response.raise_for_status()
        response = requests.post(OLLAMA_EMBED_URL, json=payload, timeout=120)

    response.raise_for_status()
    result = response.json()
    return result["embeddings"][0]
