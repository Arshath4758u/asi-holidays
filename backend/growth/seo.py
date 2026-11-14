import json

from ai import client as ai_client

MAX_TITLE = 60
MAX_DESC = 155

SYSTEM = (
    "You write search-engine metadata and a short description for a travel company's package page. "
    "Use ONLY the facts given in the input. Never invent prices, dates, hotels, inclusions or reviews. "
    "Return a JSON object with keys: meta_title (at most 60 characters), "
    "meta_description (at most 155 characters), body (about 120 words)."
)


def _fallback(package):
    summary = (getattr(package, "summary", "") or "").strip()
    return {
        "meta_title": f"{package.title} | ASI Global Travel"[:MAX_TITLE],
        "meta_description": (summary or f"Plan {package.title} with ASI Global Travel. Personal planning and a checked quote.")[:MAX_DESC],
        "body": summary or package.inclusions or "",
    }


def generate(package):
    """Return (draft, used_ai). Uses Claude when a key is set, otherwise plain text from the package fields.
    Every draft still needs human approval before it is published."""
    if not ai_client.available():
        return _fallback(package), False
    facts = {
        "title": package.title,
        "summary": getattr(package, "summary", ""),
        "inclusions": package.inclusions,
        "exclusions": package.exclusions,
    }
    try:
        data = ai_client.complete_json(SYSTEM, json.dumps(facts, ensure_ascii=False), max_tokens=700)
    except Exception:
        return _fallback(package), False
    base = _fallback(package)
    return {
        "meta_title": str(data.get("meta_title") or base["meta_title"])[:MAX_TITLE],
        "meta_description": str(data.get("meta_description") or base["meta_description"])[:MAX_DESC],
        "body": str(data.get("body") or base["body"]),
    }, True
