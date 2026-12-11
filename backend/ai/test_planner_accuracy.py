from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from ai.intent import TRIP_TYPES, smart_match
from ai.services import catalogue

CASES = [
    ("Saudi", "umrah"),
    ("umrah trip", "umrah"),
    ("Dubai", "dubai"),
    ("UAE 4 days", "dubai"),
    ("honeymoon in Maldives", "maldives"),
    ("couple trip to Mauritius", "mauritius"),
    ("family holiday in Malaysia", "malaysia"),
    ("5 days family Singapore", "singapore"),
    ("Europe 9 days", "central-europe"),
    ("long weekend near Chennai", None),
    ("tour of Antarctica", None),
    ("group tour for friends", ("type", "group")),
    ("for my parents, easy pace", ("type", "seniors")),
    ("Switzerland", "swiss"),
    ("Japan", "japan"),
    ("honeymoon", ("type", "honeymoon")),
]


class PlannerAccuracyTests(TestCase):
    def setUp(self):
        call_command("import_catalogue", stdout=StringIO())

    def test_accuracy_on_known_requests(self):
        cat = catalogue()
        by = {c["slug"]: c for c in cat}
        right = 0
        failures = []
        for query, expected in CASES:
            picks, strong = smart_match(query, cat)
            slugs = [s for s, _ in picks]
            if expected is None:
                ok = not slugs
            elif isinstance(expected, tuple):
                ok = bool(slugs) and all(TRIP_TYPES[expected[1]][1](by[s]) for s in slugs)
            else:
                ok = bool(slugs) and any(expected in s for s in slugs)
            if ok:
                right += 1
            else:
                failures.append((query, slugs))
        accuracy = right / len(CASES)
        print(f"\nPlanner accuracy: {right}/{len(CASES)} = {accuracy:.0%}", failures)
        self.assertGreaterEqual(accuracy, 0.9, failures)

    def test_destination_is_never_mixed(self):
        picks, _ = smart_match("Saudi", catalogue())
        self.assertTrue(picks)
        for slug, _ in picks:
            self.assertIn("umrah", slug)

    def test_budget_is_respected(self):
        cat = catalogue()
        by = {c["slug"]: c for c in cat}
        picks, _ = smart_match("family trip under 30000", cat)
        for slug, _ in picks:
            self.assertLessEqual(by[slug]["price_from_inr"], 30000)

    def test_nonsense_is_no_match(self):
        self.assertEqual(smart_match("long weekend near Chennai", catalogue()), ([], False))
