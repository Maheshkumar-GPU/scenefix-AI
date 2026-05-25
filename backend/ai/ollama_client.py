import requests
from config import OLLAMA_URL, OLLAMA_MODEL


def ask_ollama(prompt: str):

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json()["response"]

    return "Error communicating with Ollama"