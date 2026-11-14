from datetime import date
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from packages.models import Package

from .engine import estimate
from .models import PricingRule


def make_package(**kw):
    data = dict(title="Munnar Hills", slug="munnar-hills", destination="Munnar", duration_days=4,
                summary="Tea hills.", price_from=20000, inclusions="Hotel", exclusions="Flights", is_published=True)
    data.update(kw)
    return Package.objects.create(**data)


class EngineTests(TestCase):
    def setUp(self):
        self.pkg = make_package()
        self.rule = PricingRule.objects.create(package=self.pkg, configured=True)

    def test_base_price_for_two_adults(self):
        r = estimate(self.rule, self.pkg, adults=2)
        self.assertEqual(r["per_adult"], 20000)
        self.assertEqual(r["total"], 40000)

    def test_hotel_multiplier(self):
        self.rule.premium_multiplier = Decimal("1.50")
        r = estimate(self.rule, self.pkg, adults=1, hotel="premium")
        self.assertEqual(r["per_adult"], 30000)

    def test_extra_days_use_rate(self):
        self.rule.extra_day_rate = Decimal("3000")
        r = estimate(self.rule, self.pkg, adults=1, days=6)
        self.assertEqual(r["per_adult"], 26000)

    def test_peak_season_only_in_peak_months(self):
        self.rule.peak_months = "4,5"
        self.rule.peak_multiplier = Decimal("1.20")
        self.assertEqual(estimate(self.rule, self.pkg, adults=1, month=4)["per_adult"], 24000)
        self.assertEqual(estimate(self.rule, self.pkg, adults=1, month=12)["per_adult"], 20000)

    def test_children_and_single_supplement(self):
        self.rule.child_fare_percent = 50
        self.rule.single_supplement = Decimal("2000")
        r = estimate(self.rule, self.pkg, adults=2, children=1, single_rooms=1)
        self.assertEqual(r["child_total"], 10000)
        self.assertEqual(r["single_supplement_total"], 2000)
        self.assertEqual(r["total"], 40000 + 10000 + 2000)

    def test_group_discount_applies_from_threshold(self):
        self.rule.group_discount_from = 4
        self.rule.group_discount_percent = Decimal("10")
        self.assertEqual(estimate(self.rule, self.pkg, adults=3)["group_discount_percent"], 0)
        r = estimate(self.rule, self.pkg, adults=4)
        self.assertEqual(r["group_discount_amount"], 8000)
        self.assertEqual(r["total"], 72000)

    def test_unconfigured_rule_is_flagged(self):
        self.rule.configured = False
        self.assertIn("not yet confirmed", estimate(self.rule, self.pkg, adults=1)["note"])

    def test_bad_inputs_refused(self):
        with self.assertRaises(ValueError):
            estimate(self.rule, self.pkg, adults=0, children=0)
        with self.assertRaises(ValueError):
            estimate(self.rule, self.pkg, adults=1, hotel="luxury")
        with self.assertRaises(ValueError):
            estimate(self.rule, self.pkg, adults=1, single_rooms=2)


class PricingApiTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.pkg = make_package()
        PricingRule.objects.create(package=self.pkg, configured=True)

    def test_public_estimate(self):
        r = self.api.post("/api/pricing/estimate/", {"slug": "munnar-hills", "adults": 2}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["total"], 40000)

    def test_estimate_unknown_package(self):
        r = self.api.post("/api/pricing/estimate/", {"slug": "nope", "adults": 2}, format="json")
        self.assertEqual(r.status_code, 404)

    def test_group_quote_is_staff_only(self):
        body = {"slug": "munnar-hills", "travellers": [{"type": "adult"}, {"type": "child"}]}
        self.assertIn(self.api.post("/api/pricing/group-quote/", body, format="json").status_code, (401, 403))

    def test_group_quote_for_staff(self):
        from django.contrib.auth.models import User
        staff = User.objects.create_user("staffer", password="x", is_staff=True, is_superuser=True)
        self.api.force_authenticate(staff)
        body = {"slug": "munnar-hills", "travellers": [
            {"type": "adult"}, {"type": "adult", "single": True}, {"type": "child"}]}
        r = self.api.post("/api/pricing/group-quote/", body, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["travellers_count"], 3)
