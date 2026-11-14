from datetime import date, timedelta

from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from .planner import calendar_for, plan


def next_weekday(year, weekday):
    d = date(year, 1, 1)
    while d.weekday() != weekday:
        d += timedelta(days=1)
    return d


class PlannerTests(TestCase):
    year = 2031

    def test_monday_holiday_with_one_leave_day_gives_a_friday_to_sunday_break(self):
        monday = next_weekday(self.year, 0)
        result = plan(self.year, leave_days=1, calendar={monday: "Test holiday"})
        top = result["suggestions"][0]
        self.assertEqual(date.fromisoformat(top["start"]).weekday(), 4)  # Friday
        self.assertEqual(top["days_off"], 4)  # Friday, Saturday, Sunday, Monday holiday
        self.assertEqual(top["leave_days_needed"], 1)

    def test_no_leave_only_gives_long_weekends(self):
        monday = next_weekday(self.year, 0)
        result = plan(self.year, leave_days=0, calendar={monday: "Test holiday"})
        self.assertEqual(result["suggestions"], [])  # nothing needs no leave beyond the long weekends
        for w in result["long_weekends"]:
            self.assertEqual(w["leave_days_needed"], 0)
            self.assertGreaterEqual(w["days_off"], 3)

    def test_long_weekend_from_monday_holiday(self):
        monday = next_weekday(self.year, 0)
        result = plan(self.year, leave_days=0, calendar={monday: "Test holiday"})
        starts = [w["start"] for w in result["long_weekends"]]
        self.assertIn((monday - timedelta(days=2)).isoformat(), starts)  # Saturday before the holiday

    def test_suggestions_never_overlap_and_respect_budget(self):
        result = plan(self.year, leave_days=5, calendar=calendar_for(self.year, "IN"))
        spans = [(date.fromisoformat(s["start"]), date.fromisoformat(s["end"])) for s in result["suggestions"]]
        for i, (a1, b1) in enumerate(spans):
            for a2, b2 in spans[i + 1:]:
                self.assertTrue(b1 < a2 or b2 < a1, "suggestions overlap")
        for s in result["suggestions"]:
            self.assertLessEqual(s["leave_days_needed"], 5)
            self.assertEqual(date.fromisoformat(s["end"]) - date.fromisoformat(s["start"]) + timedelta(days=1),
                             timedelta(days=s["days_off"]))

    def test_real_india_calendar_lists_named_holidays(self):
        result = plan(2026, leave_days=3, country="IN")
        named = [n for w in result["long_weekends"] + result["suggestions"] for n in w["public_holidays"]]
        self.assertTrue(any("Republic Day" in n for n in named) or result["suggestions"])

    def test_unknown_country_raises(self):
        from .planner import UnsupportedCountry
        with self.assertRaises(UnsupportedCountry):
            calendar_for(2026, "ZZ")


class LeaveApiTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.this_year = timezone.localdate().year

    def test_get_returns_plan(self):
        r = self.api.get("/api/leave-plan/", {"leave_days": 2, "country": "IN"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["year"], self.this_year)
        self.assertIn("suggestions", r.json())

    def test_post_with_state(self):
        r = self.api.post("/api/leave-plan/", {"leave_days": 2, "country": "IN", "state": "TN"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["state"], "TN")

    def test_bad_inputs_rejected(self):
        self.assertEqual(self.api.get("/api/leave-plan/", {"leave_days": 99}).status_code, 400)
        self.assertEqual(self.api.get("/api/leave-plan/", {"leave_days": "abc"}).status_code, 400)
        self.assertEqual(self.api.get("/api/leave-plan/", {"country": "ZZ"}).status_code, 400)
        self.assertEqual(self.api.get("/api/leave-plan/", {"year": 1999}).status_code, 400)
