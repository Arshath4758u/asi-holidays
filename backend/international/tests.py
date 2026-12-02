from datetime import date
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from packages.models import Package

from .models import CurrencyRate, DestinationGuide


class InternationalTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.usd = CurrencyRate.objects.create(code="USD", name="US Dollar", per_inr=Decimal("0.012"),
                                               rate_date=date(2026, 11, 1), is_active=True)
        CurrencyRate.objects.create(code="GBP", name="Pound", per_inr=Decimal("0.009"),
                                    rate_date=date(2026, 11, 1), is_active=False)
        Package.objects.create(title="Malaysia Trip", slug="my-trip", destination="Malaysia", region="international",
                               category="holiday", tour_type="fit", departure_cities="Chennai",
                               duration_days=5, price_from=45000, summary="x", is_published=True)
        Package.objects.create(title="Hidden", slug="hidden", destination="Malaysia", region="international",
                               category="holiday", duration_days=5, price_from=1, summary="x", is_published=False)

    def test_currency_list_shows_which_rates_are_set(self):
        rows = {c["code"]: c for c in self.api.get("/api/currencies/").json()}
        self.assertTrue(rows["USD"]["has_rate"])
        self.assertFalse(rows["GBP"]["has_rate"])

    def test_all_destinations_listed_with_pending_defaults(self):
        rows = self.api.get("/api/destinations/").json()
        self.assertEqual(len(rows), 36)
        self.assertEqual(rows[0]["best_time"], "To be confirmed")

    def test_detail_shows_only_published_packages_and_guide(self):
        DestinationGuide.objects.create(name="Malaysia", best_time="Nov to Feb", is_published=True)
        data = self.api.get("/api/destinations/malaysia/").json()
        self.assertEqual(data["best_time"], "Nov to Feb")
        self.assertEqual([p["slug"] for p in data["packages"]], ["my-trip"])

    def test_unpublished_guide_is_hidden(self):
        DestinationGuide.objects.create(name="Malaysia", best_time="Secret", is_published=False)
        self.assertEqual(self.api.get("/api/destinations/malaysia/").json()["best_time"], "To be confirmed")

    def test_unknown_destination_404(self):
        self.assertEqual(self.api.get("/api/destinations/atlantis/").status_code, 404)

    def test_finder_by_text_and_budget(self):
        r = self.api.get("/api/finder/", {"q": "malaysia", "max_price": 50000}).json()
        self.assertEqual([d["name"] for d in r["destinations"]], ["Malaysia"])
        self.assertEqual([p["slug"] for p in r["packages"]], ["my-trip"])
        r2 = self.api.get("/api/finder/", {"max_price": 1000}).json()
        self.assertEqual(r2["packages"], [])

    def test_finder_by_length(self):
        names = [d["name"] for d in self.api.get("/api/finder/", {"min_days": 8}).json()["destinations"]]
        self.assertIn("Central Europe", names)
        self.assertNotIn("Malaysia", names)
