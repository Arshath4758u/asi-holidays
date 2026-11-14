import re

STOP = {"the", "and", "for", "you", "your", "are", "can", "what", "how", "is", "do", "does", "with",
        "that", "this", "have", "there", "about", "any", "if", "my", "me", "a", "an", "of", "to", "in",
        "on", "it", "be", "will", "when", "where", "would", "should", "please"}


def _tokens(text):
    # First 5 letters, so "cancel" and "cancellation" match each other.
    return {w[:5] for w in re.findall(r"[a-z]+", (text or "").lower()) if len(w) > 2 and w not in STOP}


def best_faq(question, faqs, min_score=2):
    """Pick the approved FAQ that best matches the question, or None.
    Keyword hits count double. Only the rows passed in are considered."""
    asked = _tokens(question)
    best, best_score = None, 0
    for faq in faqs:
        score = 2 * len(asked & _tokens(faq.keywords.replace(",", " "))) + len(asked & _tokens(faq.question))
        if score > best_score:
            best, best_score = faq, score
    return best if best_score >= min_score else None
