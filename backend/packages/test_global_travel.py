import json
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from content.models import PolicyPage, SiteSettings
from packages.destinations import DESTINATIONS
from packages.models import Package

CATALOGUE = Path(__file__).resolve().parent / "data" / "catalogue.json"


class CatalogueImportTests(TestCase):
    def test_catalogue_has_47_tours_and_36_destinations(self):
        self.assertEqual(len(json.loads(CATALOGUE.read_text(encoding="utf8"))), 47)
        self.assertEqual(len(DESTINATIONS), 36)

    def test_import_publishes_tours_with_kwd_prices_and_request_a_quote(self):
        call_command("import_catalogue", stdout=StringIO())
        self.assertEqual(Package.objects.filter(is_published=True).count(), 47)
        self.assertEqual(Package.objects.filter(price_on_request=True).count(), 8)
        dubai = Package.objects.get(slug__startswith="tour-1-")
        self.assertEqual(dubai.price_from, 25400)
        self.assertEqual(dubai.price_currency, "INR")
        self.assertIn("Day 1", dubai.itinerary)

    def test_import_unpublishes_old_packages_and_sets_indian_terms(self):
        Package.objects.create(title="Old sample", slug="sample-old", destination="Kerala", region="india",
                               category="holiday", duration_days=5, price_from=18000, summary="x", is_published=True)
        call_command("import_catalogue", stdout=StringIO())
        self.assertFalse(Package.objects.get(slug="sample-old").is_published)
        self.assertIn("Hotel Rate Fluctuations", PolicyPage.objects.get(slug="terms").body)

    def test_import_is_safe_to_rerun(self):
        call_command("import_catalogue", stdout=StringIO())
        call_command("import_catalogue", stdout=StringIO())
        self.assertEqual(Package.objects.filter(slug__startswith="tour-").count(), 47)

    def test_setup_sets_contact_details(self):
        call_command("setup_global_travel", stdout=StringIO())
        site = SiteSettings.load()
        self.assertEqual(site.whatsapp_number, "917339516033")
        self.assertEqual(site.phone_display, "+91 73395 16033")
