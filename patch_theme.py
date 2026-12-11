import pathlib
s = pathlib.Path("backend/config/settings.py")
t = s.read_text(encoding="utf8")
anchor = '"django.contrib.auth.context_processors.auth",'
assert t.count(anchor) == 1, "settings anchor not found"
if '"config.context.theme"' not in t:
    t = t.replace(anchor, anchor + '\n                "config.context.theme",')
    s.write_text(t, encoding="utf8")
print("settings updated")
