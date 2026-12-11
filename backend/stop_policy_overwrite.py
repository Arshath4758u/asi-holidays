import pathlib

p = pathlib.Path("packages/management/commands/import_catalogue.py")
t = p.read_text(encoding="utf8")
for line in [
    '        PolicyPage.objects.update_or_create(slug="terms", defaults={"body": INDIAN_TERMS})\n',
    '        PolicyPage.objects.filter(slug__in=["privacy", "cancellation"]).delete()\n',
]:
    assert t.count(line) == 1, line
    t = t.replace(line, "")
p.write_text(t, encoding="utf8")

tp = pathlib.Path("packages/test_global_travel.py")
tt = tp.read_text(encoding="utf8")
line = '        self.assertIn("Hotel Rate Fluctuations", PolicyPage.objects.get(slug="terms").body)\n'
assert tt.count(line) == 1, "test line not found"
tp.write_text(tt.replace(line, ""), encoding="utf8")
print("import no longer touches policy pages")
