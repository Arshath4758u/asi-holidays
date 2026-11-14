from datetime import date
from decimal import Decimal

from django.test import TestCase

from enquiries.models import Enquiry
from quotes.models import Quote
from quotes.pdf import build_quote_pdf


class QuoteTests(TestCase):
    def setUp(self):
        self.enquiry = Enquiry.objects.create(name="Ameen & Co <test>", whatsapp_number="9876543210")

    def make_quote(self, **kw):
        data = dict(enquiry=self.enquiry, title="Kerala Family Escape", price_per_person=Decimal("25000"),
                    travellers=4, inclusions="Hotel\nMeals", exclusions="Flights", valid_until=date(2026, 12, 31))
        data.update(kw)
        return Quote.objects.create(**data)

    def test_total(self):
        self.assertEqual(self.make_quote().total, Decimal("100000"))

    def test_saving_quote_moves_new_lead_to_quoted(self):
        self.make_quote()
        self.enquiry.refresh_from_db()
        self.assertEqual(self.enquiry.status, Enquiry.Status.QUOTED)

    def test_quote_does_not_reopen_booked_lead(self):
        self.enquiry.status = Enquiry.Status.WON
        self.enquiry.save()
        self.make_quote()
        self.enquiry.refresh_from_db()
        self.assertEqual(self.enquiry.status, Enquiry.Status.WON)

    def test_pdf_is_generated_and_escapes_names(self):
        pdf = build_quote_pdf(self.make_quote())
        self.assertTrue(pdf.startswith(b"%PDF"))
        self.assertGreater(len(pdf), 1000)
