from django.core.management import call_command
from django.core.management.base import BaseCommand
from io import StringIO
from django.test import TestCase

from content.models import SiteSettings
from packages.destinations import DESTINATIONS
from packages.models import Package


class GlobalTravelSetupTests(TestCase):
    def test_fifteen_destinations_defined(self):
        self.assertEqual(len(DESTINATIONS), 15)

    def test_setup_creates_drafts_and_sets_contact(self):
        out = StringIO()
        call_command("setup_global_travel", stdout=out)
        self.assertEqual(Package.objects.filter(is_published=False, tour_type="fit").count(), 15)
        self.assertEqual(Package.objects.filter(is_published=True).count(), 0)
        site = SiteSettings.load()
        self.assertEqual(site.whatsapp_number, "917339516033")
        self.assertEqual(site.phone_display, "+91 73395 16033")

    def test_setup_is_safe_to_rerun_and_keeps_edits(self):
        call_command("setup_global_travel", stdout=StringIO())
        pkg = Package.objects.get(slug="malaysia-holiday")
        pkg.price_from = 45000
        pkg.save()
        out = StringIO()
        call_command("setup_global_travel", stdout=out)
        self.assertIn("0 new draft", out.getvalue())
        pkg.refresh_from_db()
        self.assertEqual(pkg.price_from, 45000)
