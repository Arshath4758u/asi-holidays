import pathlib

S = pathlib.Path("ai/services.py")
t = S.read_text(encoding="utf8")

assert t.count('STOP = {"for", ') == 1
t = t.replace('STOP = {"for", ', 'STOP = {"holiday", "holidays", "tour", "tours", "trip", "package", "packages", "for", ')

assert t.count('"rest": "relax", "holiday": "relax",') == 1
t = t.replace('"rest": "relax", "holiday": "relax",', '"rest": "relax",')

s = t.index("def keyword_match(query, cat):")
e = t.index("def plan_trip(query, request=None):")
new = '''DURATION_RX = re.compile(r"(\\d{1,2})\\s*(?:days?|nights?|d)\\b", re.I)


def wanted_days(query):
    m = DURATION_RX.search(query)
    return int(m.group(1)) if m else None


def keyword_match(query, cat):
    words = query_words(query)
    wanted = wanted_days(query)
    scored = []
    for c in cat:
        hay = (c["text"] + " " + c["moods"] + " " + " ".join(c["food"] + c["good_for"])).lower()
        hits = [w for w in words if w in hay]
        gap = abs(c["days"] - wanted) if wanted and c["days"] else None
        if not hits and gap is None:
            continue
        score = len(hits) * 10 - (gap or 0)
        scored.append((score, c, hits, gap))
    scored.sort(key=lambda x: -x[0])
    out = []
    for _, c, hits, gap in scored[:3]:
        parts = []
        if hits:
            parts.append("Matches your request: " + ", ".join(hits[:6]))
        if gap is not None:
            if gap <= 1:
                parts.append(f"about {wanted} days")
            else:
                parts.append(f"closest length to {wanted} days is {c['days']} days")
        out.append((c["slug"], "; ".join(parts)))
    return out


'''
S.write_text(t[:s] + new + t[e:], encoding="utf8")
print("planner updated")
