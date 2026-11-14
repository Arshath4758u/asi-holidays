from datetime import date, timedelta
from io import StringIO
import os
import tempfile

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from enquiries.models import Enquiry
from packages.models import Package
from growth.models import Offer, PageSEO, Unsubscribe
from growth.seo import generate


def package(**kw):
    data = dict(title="Munnar Hills", slug="munnar-hills", destination="Munnar", duration_days=4,
                summary="Tea hills and mild weather.", price_from=18000, inclusions="Hotel\nMeals",
                exclusions="Flights", is_published=True)
    data.update(kw)
    return Package.objects.create(**data)


class SEOTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.pkg = package()

    def test_fallback_draft_without_ai_key(self):
        draft, used_ai = generate(self.pkg)
        self.assertFalse(used_ai)
        self.assertLessEqual(len(draft["meta_title"]), 60)
        self.assertLessEqual(len(draft["meta_description"]), 155)

    def test_unapproved_text_is_never_published(self):
        PageSEO.objects.create(slug="munnar-hills", package=self.pkg, meta_title="T", meta_description="D", body="B")
        self.assertEqual(self.api.get("/api/seo/munnar-hills/").status_code, 404)

    def test_approved_text_is_published_and_edits_reset_approval(self):
        page = PageSEO.objects.create(slug="munnar-hills", package=self.pkg, meta_title="T",
                                      meta_description="D", body="B", approved=True)
        self.assertEqual(self.api.get("/api/seo/munnar-hills/").json()["meta_title"], "T")
        page.body = "Changed text"
        page.save()
        page.refresh_from_db()
        self.assertFalse(page.approved)
        self.assertEqual(self.api.get("/api/seo/munnar-hills/").status_code, 404)


class OfferTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        today = timezone.localdate()
        self.live = Offer.objects.create(title="Monsoon sale", slug="monsoon", is_active=True,
                                         valid_until=today + timedelta(days=5))
        Offer.objects.create(title="Old offer", slug="old", is_active=True, valid_until=today - timedelta(days=1))
        Offer.objects.create(title="Draft offer", slug="draft", is_active=False)

    def test_only_live_offers_listed(self):
        slugs = [o["slug"] for o in self.api.get("/api/offers/").json()]
        self.assertEqual(slugs, ["monsoon"])

    def test_views_are_counted(self):
        self.api.get("/api/offers/monsoon/")
        self.api.get("/api/offers/monsoon/")
        self.live.refresh_from_db()
        self.assertEqual(self.live.views, 2)
        self.assertEqual(self.api.get("/api/offers/old/").status_code, 404)


class UnsubscribeAndExportTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        Enquiry.objects.create(name="Yes", whatsapp_number="+91 98765 43210", consent_followup=True)
        Enquiry.objects.create(name="No", whatsapp_number="9123456789", consent_followup=False)
        Enquiry.objects.create(name="Opted out", whatsapp_number="9000000001", consent_followup=True)

    def test_unsubscribe_removes_from_export(self):
        r = self.api.post("/api/unsubscribe/", {"whatsapp_number": "9000000001"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(Unsubscribe.objects.filter(whatsapp_number="9000000001").exists())
        out = os.path.join(tempfile.mkdtemp(), "list.csv")
        call_command("export_broadcast_list", "--out", out, stdout=StringIO())
        with open(out, encoding="utf-8") as fh:
            body = fh.read()
        self.assertIn("919876543210", body)
        self.assertNotIn("9000000001", body)
        self.assertNotIn("9123456789", body)  # never consented

    def test_unsubscribe_response_is_the_same_for_unknown_numbers(self):
        r = self.api.post("/api/unsubscribe/", {"whatsapp_number": "12"}, format="json")
        self.assertEqual(r.status_code, 200)

    def test_sitemap_lists_published_packages_only(self):
        package(title="Live", slug="live-one", is_published=True)
        package(title="Hidden", slug="hidden-one", is_published=False)
        body = self.client.get("/sitemap.xml").content.decode()
        self.assertIn("/packages/live-one", body)
        self.assertNotIn("hidden-one", body)

    def test_robots_points_to_sitemap(self):
        body = self.client.get("/robots.txt").content.decode()
        self.assertIn("Disallow: /admin/", body)
        self.assertIn("/sitemap.xml", body)
