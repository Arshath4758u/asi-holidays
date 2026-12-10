import pathlib

TERMS = """TERMS & CONDITIONS

Hotel Rate Fluctuations: Hotel rates may vary at any time of the year due to several factors, including holiday weekends, conventions, festivals, special events, blackout dates, weather conditions, and seasonal demand.

Package Pricing: The quoted price is on a per-person basis, based on twin-sharing accommodation, and is subject to availability at the time of booking.

Hotel Changes & Peak Periods: Any hotel changes or travel during peak periods will involve additional costs.

Alternative Arrangements: Travel Club Holidays reserves the right to provide alternative hotel accommodation and transfers of an equivalent or higher standard, subject to availability.

Wi-Fi: Wi-Fi availability is at the discretion of the hotel. If additional charges apply, the guest must pay directly to the hotel.

Hotel Incidentals: Guests may be required to provide a credit card or cash deposit at the hotel towards incidental expenses. No charges will be levied unless guests use services not included in the package. Any incidental expenses must be settled directly by the guest with the hotel.

Unused Services: No refunds, either in part or in full, will be provided for any unused services included in the package, such as ground transportation, meals, accommodation or sightseeing tours.

Governing Law & Jurisdiction: Any complaints, disputes or claims arising from this package or the services provided by Travel Club Holidays shall be handled in accordance with the applicable laws of the State of Kuwait and shall be subject to the jurisdiction of the competent courts of Kuwait."""

# 1. Import command: new terms text, and remove the privacy and cancellation pages
p = pathlib.Path("backend/packages/management/commands/import_catalogue.py")
t = p.read_text(encoding="utf8")
s = t.index('INDIAN_TERMS = """')
e = t.index('"""', s + len('INDIAN_TERMS = """')) + 3
t = t[:s] + 'INDIAN_TERMS = """' + TERMS + '"""' + t[e:]
anchor = '        PolicyPage.objects.update_or_create(slug="terms", defaults={"body": INDIAN_TERMS})\n'
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + '        PolicyPage.objects.filter(slug__in=["privacy", "cancellation"]).delete()\n')
p.write_text(t, encoding="utf8")
print("import command updated")

# 2. Footer: remove the privacy and cancellation links
f = pathlib.Path("frontend/src/components/Footer.jsx")
ft = f.read_text(encoding="utf8")
for line in ['          <p><Link to="/policies#privacy">Privacy policy</Link></p>\n',
             '          <p><Link to="/policies#cancellation">Cancellation and refunds</Link></p>\n']:
    assert ft.count(line) == 1
    ft = ft.replace(line, "")
f.write_text(ft, encoding="utf8")
print("footer updated")

# 3. Test: check the new terms text
tp = pathlib.Path("backend/packages/test_global_travel.py")
tt = tp.read_text(encoding="utf8")
old = 'self.assertIn("laws of India", PolicyPage.objects.get(slug="terms").body)'
assert tt.count(old) == 1
tp.write_text(tt.replace(old, 'self.assertIn("Hotel Rate Fluctuations", PolicyPage.objects.get(slug="terms").body)'), encoding="utf8")
print("test updated")
