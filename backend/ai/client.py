import json
import os

import httpx
from django.conf import settings


class AIUnavailable(Exception):
    pass


def provider():
    """'ollama' if a local Ollama model is configured, 'anthropic' if a key is set, otherwise None."""
    if os.environ.get("OLLAMA_MODEL"):
        return "ollama"
    if settings.ANTHROPIC_API_KEY:
        return "anthropic"
    return None


def available():
    return provider() is not None


def _ollama(system, user, max_tokens):
    url = os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")
    body = {
        "model": os.environ["OLLAMA_MODEL"],
        "stream": False,
        "format": "json",
        "options": {"num_predict": max_tokens, "temperature": 0.2},
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    }
    resp = httpx.post(f"{url}/api/chat", json=body, timeout=120)
    resp.raise_for_status()
    return resp.json()["message"]["content"]


def _anthropic(system, user, model, max_tokens):
    import anthropic

    client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY, timeout=30)
    resp = client.messages.create(
        model=model or settings.ANTHROPIC_MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(b.text for b in resp.content if b.type == "text")


def complete(system, user, model=None, max_tokens=1200):
    name = provider()
    if name == "ollama":
        return _ollama(system, user, max_tokens)
    if name == "anthropic":
        return _anthropic(system, user, model, max_tokens)
    raise AIUnavailable("No AI provider is set. Set OLLAMA_MODEL or ANTHROPIC_API_KEY.")


def complete_json(system, user, model=None, max_tokens=1200):
    text = complete(system + "\n\nReply with one JSON object only. No markdown, no commentary.", user, model, max_tokens)
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Model did not return JSON")
    return json.loads(text[start : end + 1])
