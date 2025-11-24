import requests
from src.config.settings import settings

def chat_completion(messages: list, temperature: float = None, max_tokens: int = None, timeout: int | None = None):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": settings.GROQ_MODEL,
        "messages": messages,
        "temperature": temperature or settings.GROQ_TEMPERATURE,
        "max_tokens": max_tokens or settings.GROQ_MAX_TOKENS,
        "stream": False,
    }

    resp = requests.post(url, json=payload, headers=headers, timeout=timeout or settings.GROQ_TIMEOUT_SECONDS)

    if resp.status_code != 200:
        raise RuntimeError(f"Groq API error: {resp.status_code} - {resp.text}")

    return resp.json()
