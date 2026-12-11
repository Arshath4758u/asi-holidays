import pathlib

S = pathlib.Path("ai/services.py")
t = S.read_text(encoding="utf8")

NEW_KEYWORD = """def keyword_match(query, cat):
    \"\"\"Rules first (destination, days, budget, trip type), then plain word matching for anything else.\"\"\"
    from .intent import smart_match
    picks, strong = smart_match(query, cat)
    if strong or picks:
        return picks
    words = query_words(query)
    scored = []
    for c in cat:
        hay = (c["text"] + " " + c["moods"] + " " + " ".join(c["food"] + c["good_for"])).lower()
        hits = [w for w in words if w in hay]
        if hits:
            scored.append((len(hits), c["slug"], hits))
    scored.sort(key=lambda x: -x[0])
    return [(slug, "Matches your request: " + ", ".join(hits[:6])) for _, slug, hits in scored[:3]]


"""

NEW_PLAN = r"""def plan_trip(query, request=None):
    query = query.strip()[:300]
    cat = catalogue()
    by_slug = {c["slug"] for c in cat}
    picks, intro, ai_ok = [], "", False
    from .intent import smart_match
    rule_picks, strong = smart_match(query, cat)
    if strong:
        picks = rule_picks
    elif client.available() and cat:
        try:
            data = client.complete_json(SYSTEM_PLAN, f"<catalogue>{_dump(cat)}</catalogue>\n<trip_request>{query}</trip_request>")
            intro = str(data.get("intro", ""))[:600]
            picks = [(m["slug"], str(m.get("reason", ""))[:300]) for m in data.get("matches", [])[:3] if m.get("slug") in by_slug]
            ai_ok = True
        except Exception:
            logger.exception("AI trip planner failed")
    if not ai_ok and not strong:
        picks = keyword_match(query, cat)
    if not intro:
        intro = ("Here are approved ASI Global Travel packages that match your request. A consultant confirms every quote."
                 if picks else
                 "We could not find an exact match. Tell us your plan on WhatsApp and a consultant will build it for you.")
    pkgs = {p.slug: p for p in Package.objects.filter(slug__in=[s for s, _ in picks], is_published=True)}
    matches = [{"package": PackageListSerializer(pkgs[s], context={"request": request}).data, "reason": r} for s, r in picks if s in pkgs]
    return {"intro": intro, "matches": matches, "ai": ai_ok}


"""

END = "# ---------------------------------------------------------------- quote checker"
s1 = t.index("def keyword_match(query, cat):")
s2 = t.index("def plan_trip(query, request=None):")
s3 = t.index(END)
t = t[:s1] + NEW_KEYWORD + NEW_PLAN + t[s3:]
S.write_text(t, encoding="utf8")
print("planner connected: rules first, AI only when the rules find nothing")
