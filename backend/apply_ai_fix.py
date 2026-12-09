import pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf8")
    assert t.count(old) == count, (path, old[:70], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf8")
    print("updated", path)

def replace_between(path, start_marker, end_marker, new_block):
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf8")
    s = t.index(start_marker)
    e = t.index(end_marker)
    p.write_text(t[:s] + new_block + t[e:], encoding="utf8")
    print("replaced block in", path)

# 1. Import command: set category, moods and food/family flags from the tagging rules
IMP = "packages/management/commands/import_catalogue.py"
sub(IMP, "from packages.models import Package\n", "from packages.models import Package\nfrom packages.tagging import tags_for\n")
sub(IMP, "                    category=Package.Category.HOLIDAY,\n", "")
sub(IMP, '                    is_featured=t["key"] in FEATURED_KEYS,\n                ),',
        '                    is_featured=t["key"] in FEATURED_KEYS,\n                    **tags_for(t),\n                ),')

# 2. Planner: full tour text, everyday words, rupee prices when a rate is set
NEW_CATALOGUE = '''TRIP_SYNONYMS = {  # everyday words -> the tags used in package moods, categories and food/family flags
    "relaxing": "relax", "relaxed": "relax", "calm": "relax", "peaceful": "relax", "beach": "relax", "beaches": "relax",
    "resort": "relax", "unwind": "relax", "island": "relax", "islands": "relax", "rest": "relax", "holiday": "relax",
    "trek": "adventure", "trekking": "adventure", "safari": "adventure", "thrill": "adventure", "adventurous": "adventure",
    "hiking": "adventure", "wildlife": "adventure", "mountain": "adventure", "mountains": "adventure", "snow": "adventure",
    "parents": "seniors", "elders": "seniors", "grandparents": "seniors", "senior": "seniors", "old": "seniors",
    "children": "kids", "kid": "kids", "child": "kids", "baby": "kids", "kids": "kids",
    "family": "family", "families": "family",
    "friends": "group", "friend": "group", "group": "group", "groups": "group", "colleagues": "group",
    "office": "corporate", "team": "corporate", "company": "corporate", "corporate": "corporate",
    "couple": "honeymoon", "couples": "honeymoon", "honeymoon": "honeymoon", "romantic": "honeymoon",
    "wedding": "honeymoon", "anniversary": "honeymoon",
    "heritage": "culture", "history": "culture", "historical": "culture", "food": "culture", "temple": "culture",
    "temples": "culture", "culture": "culture", "cultural": "culture", "religious": "culture", "umrah": "culture",
    "pilgrimage": "culture", "city": "culture", "shopping": "culture", "sightseeing": "culture",
    "veg": "vegetarian", "vegetarian": "vegetarian", "jain": "jain", "halal": "halal",
}


def inr_price(p):
    """Price per person in rupees, or None when it cannot be known (no rate set, or price on request)."""
    if p.price_on_request:
        return None
    if p.price_currency == "INR":
        return int(p.price_from)
    from international.models import CurrencyRate
    rate = CurrencyRate.objects.filter(code=p.price_currency, is_active=True).first()
    if not rate or not rate.per_inr or float(rate.per_inr) <= 0:
        return None
    return int(float(p.price_from) / float(rate.per_inr))


def catalogue():
    items = []
    for p in Package.objects.filter(is_published=True)[:120]:
        text = " ".join([p.title, p.destination, p.summary, p.duration_label, p.highlights, p.itinerary,
                         p.inclusions, p.moods, p.get_category_display(), p.get_tour_type_display()])
        items.append({
            "slug": p.slug, "title": p.title, "destination": p.destination, "region": p.region,
            "type": p.category, "days": p.duration_days, "duration_label": p.duration_label,
            "price_from_inr": inr_price(p), "price_on_request": p.price_on_request,
            "summary": p.summary, "moods": p.moods,
            "text": " ".join(text.split())[:800],
            "food": [n for n, f in (("vegetarian", p.suits_vegetarian), ("jain", p.suits_jain), ("halal", p.suits_halal)) if f],
            "good_for": [n for n, f in (("kids", p.suits_kids), ("seniors", p.suits_seniors)) if f],
        })
    return items


def query_words(query):
    """Words from the visitor's request, with everyday words mapped to package tags."""
    words = [w for w in re.findall(r"[a-z]+", query.lower()) if w not in STOP and len(w) > 2]
    return list(dict.fromkeys(words + [TRIP_SYNONYMS[w] for w in words if w in TRIP_SYNONYMS]))


'''

NEW_KEYWORD = '''def keyword_match(query, cat):
    words = query_words(query)
    scored = []
    for c in cat:
        hay = (c["text"] + " " + c["moods"] + " " + " ".join(c["food"] + c["good_for"])).lower()
        hits = [w for w in words if w in hay]
        if hits:
            scored.append((len(hits), c["slug"], hits))
    scored.sort(key=lambda x: -x[0])
    return [(slug, "Matches your request: " + ", ".join(hits[:6])) for _, slug, hits in scored[:3]]


'''
replace_between("ai/services.py", "def catalogue():", "def _dump(obj):", NEW_CATALOGUE)
replace_between("ai/services.py", "def keyword_match(query, cat):", "def plan_trip(query, request=None):", NEW_KEYWORD)

# 3. Search: same synonyms, full text, and tours without a rupee price never match a budget
SRCH = "ai/search.py"
sub(SRCH, "from .services import RULES, STOP, _dump, catalogue", "from .services import RULES, STOP, TRIP_SYNONYMS, _dump, catalogue")
p = pathlib.Path(SRCH); t = p.read_text(encoding="utf8")
s = t.index("SYNONYMS = {  # feelings"); e = t.index("}\n", s) + 2
p.write_text(t[:s] + "SYNONYMS = TRIP_SYNONYMS\n" + t[e:], encoding="utf8")
print("updated synonyms in", SRCH)
sub(SRCH, '        hay = " ".join([c["title"], c["destination"], c["summary"], c["region"], c["type"], c["moods"], *c["food"], *c["good_for"]]).lower()',
          '        hay = (c["text"] + " " + c["moods"] + " " + " ".join(c["food"] + c["good_for"])).lower()')
sub(SRCH, '    price = {s: c["price_from_inr"] for s, c in info.items()}',
          '    UNKNOWN = 10 ** 12  # tours without a known rupee price never match a budget\n    price = {s: (c["price_from_inr"] if c["price_from_inr"] is not None else UNKNOWN) for s, c in info.items()}')
sub(SRCH, '                lowest = inr(min(price[s] for s, _ in picks))',
          '                known = [price[s] for s, _ in picks if price[s] < UNKNOWN]\n                lowest = inr(min(known)) if known else ""')
sub(SRCH, '                note = (f"The packages that match start at {lowest} per person, above your budget of {inr(budget)}. "',
          '                note = ((f"The packages that match start at {lowest} per person, above your budget of {inr(budget)}. " if known else "We cannot compare these prices with your budget until their currency rate is set. ")')
sub(SRCH, '                alternatives = [(s, f"Our lowest price: {inr(price[s])} per person") for s in sorted(info, key=lambda s: price[s])[:3]]',
          '                alternatives = [(s, f"Our lowest price: {inr(price[s])} per person") for s in sorted(info, key=lambda s: price[s]) if price[s] < UNKNOWN][:3]')
sub(SRCH, '                note = (f"Our packages start at {inr(min(price.values()))} per person, above your budget of {inr(budget)}. "',
          '                note = (f"Our packages start at {inr(min(v for v in price.values() if v < UNKNOWN))} per person, above your budget of {inr(budget)}. "')
print("all updates applied")
