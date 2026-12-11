"""Rule-based trip finder. Reads a request into fields (destination, days, budget, trip type) and filters the
catalogue strictly by them. Only tours that match are returned, so nothing is invented.

smart_match(query, cat) returns (picks, strong):
  picks  -> list of (slug, reason), at most 3
  strong -> True when the request named a destination, budget, number of days or trip type
"""
import re

DEST_ALIASES = {
    "UAE": ["uae", "dubai", "abu dhabi", "emirates"],
    "Saudi Arabia": ["saudi", "saudi arabia", "umrah", "makkah", "mecca", "madinah", "medina", "hajj"],
    "Oman": ["oman", "muscat", "salalah"],
    "India": ["india", "kerala", "golden triangle", "rajasthan", "delhi", "agra", "jaipur"],
    "Malaysia": ["malaysia", "kuala lumpur", "langkawi", "genting"],
    "Singapore": ["singapore"],
    "Thailand": ["thailand", "bangkok", "pattaya", "phuket"],
    "Indonesia (Bali)": ["bali", "indonesia"],
    "Vietnam": ["vietnam", "hanoi", "halong", "ha long", "phu quoc"],
    "Sri Lanka": ["sri lanka", "kandy", "colombo"],
    "Maldives": ["maldives"],
    "Mauritius": ["mauritius"],
    "Seychelles": ["seychelles"],
    "Kenya": ["kenya", "masai mara", "nairobi"],
    "South Africa": ["south africa", "cape town"],
    "Egypt": ["egypt", "cairo", "pyramids"],
    "Turkey": ["turkey", "istanbul", "cappadocia"],
    "Georgia": ["georgia", "tbilisi"],
    "Azerbaijan": ["azerbaijan", "baku"],
    "Nepal": ["nepal", "kathmandu"],
    "Kazakhstan": ["kazakhstan", "almaty"],
    "Uzbekistan": ["uzbekistan", "samarkand", "bukhara"],
    "Australia": ["australia", "sydney", "melbourne"],
    "China": ["china", "beijing", "shanghai"],
    "Japan": ["japan", "tokyo", "kyoto"],
    "South Korea": ["south korea", "korea", "seoul"],
    "Switzerland": ["switzerland", "swiss", "zurich", "interlaken"],
    "Italy": ["italy", "rome", "venice"],
    "Greece": ["greece", "athens", "santorini"],
    "Spain": ["spain", "barcelona", "madrid"],
    "Czech Republic": ["czech", "prague"],
    "UK & France": ["london", "paris", "france", "england", "uk"],
    "Central Europe": ["central europe", "vienna", "budapest"],
    "Western Europe": ["western europe", "amsterdam", "brussels"],
    "Europe (Grand Tours)": ["grand tour", "grand tours"],
    "USA & Canada": ["usa", "america", "canada", "new york", "toronto"],
}

REGION_ALIASES = {
    "Europe & Caucasus": ["europe", "european", "caucasus"],
    "Asia & Pacific": ["asia", "asian"],
    "Middle East & Gulf": ["middle east", "gulf"],
    "Africa & Indian Ocean": ["africa", "african"],
}

TRIP_TYPES = {
    "honeymoon": (["honeymoon", "couple", "couples", "romantic", "anniversary", "wedding"],
                  lambda c: c["type"] == "honeymoon" or "honeymoon" in c["moods"]),
    "family": (["family", "families", "kids", "children", "child", "baby"],
               lambda c: c["type"] == "family" or "kids" in c["good_for"] or "family" in c["moods"]),
    "group": (["group", "friends", "colleagues", "batch"],
              lambda c: c["type"] == "group"),
    "seniors": (["parents", "elders", "seniors", "senior", "grandparents"],
                lambda c: "seniors" in c["good_for"]),
    "corporate": (["corporate", "office", "team outing"],
                  lambda c: c["type"] == "corporate"),
}


def _has(q, phrase):
    return re.search(r"\b" + re.escape(phrase) + r"\b", q) is not None


def find_destination(q):
    best, best_len = [], 0
    for dest, aliases in DEST_ALIASES.items():
        for a in aliases:
            if _has(q, a):
                if len(a) > best_len:
                    best, best_len = [dest], len(a)
                elif len(a) == best_len and dest not in best:
                    best.append(dest)
    return best[0] if len(best) == 1 else (best[0] if best else None)


def find_region(q):
    for region, aliases in REGION_ALIASES.items():
        if any(_has(q, a) for a in aliases):
            return region
    return None


def find_days(q):
    m = re.search(r"(\d{1,2})\s*(?:days?|nights?|d)\b", q)
    if m:
        return int(m.group(1))
    if re.search(r"\b(a|one)\s+week\b", q):
        return 7
    return None


def find_budget(q):
    m = re.search(r"(?:under|below|less than|upto|up to|within|max|maximum|budget(?: of)?)\s*(?:rs\.?|inr|₹)?\s*(\d[\d,]*(?:\.\d+)?)\s*(lakhs?|k)?", q)
    if not m:
        m = re.search(r"(\d+(?:\.\d+)?)\s*(lakhs?)\s*(?:budget|per person|pp)?", q)
        if not m:
            return None
    value = float(m.group(1).replace(",", ""))
    unit = (m.group(2) or "").lower() if m.lastindex and m.lastindex >= 2 else ""
    if unit.startswith("lakh"):
        value *= 100000
    elif unit == "k":
        value *= 1000
    return int(value)


def find_type(q):
    for name, (words, _) in TRIP_TYPES.items():
        if any(_has(q, w) for w in words):
            return name
    return None


def smart_match(query, cat):
    q = " ".join(query.lower().split())
    dest = find_destination(q)
    region = None if dest else find_region(q)
    days = find_days(q)
    budget = find_budget(q)
    ttype = find_type(q)
    strong = bool(dest or region or days or budget or ttype)
    if not strong:
        return [], False

    pool = list(cat)
    if dest:
        pool = [c for c in pool if c["destination"] == dest]
    elif region:
        from packages.destinations import DESTINATIONS
        in_region = {d["name"] for d in DESTINATIONS if d["group"] == region}
        pool = [c for c in pool if c["destination"] in in_region]
    if budget:
        pool = [c for c in pool if c["price_from_inr"] is not None and c["price_from_inr"] <= budget]
    if ttype and not dest:
        pool = [c for c in pool if TRIP_TYPES[ttype][1](c)]
    if not pool:
        return [], True

    def gap(c):
        return abs(c["days"] - days) if days and c["days"] else 0

    def type_ok(c):
        return 0 if (ttype and TRIP_TYPES[ttype][1](c)) else 1

    pool.sort(key=lambda c: (gap(c), type_ok(c), c["price_from_inr"] or 10 ** 12))
    picks = []
    for c in pool[:3]:
        parts = []
        if dest:
            parts.append(dest)
        elif region:
            parts.append(region)
        if days:
            parts.append(f"about {days} days" if gap(c) <= 1 else f"closest length is {c['days']} days")
        if budget:
            parts.append(f"within INR {budget:,}")
        if ttype:
            parts.append(f"{ttype} trip")
        picks.append((c["slug"], "; ".join(parts)))
    return picks, True
