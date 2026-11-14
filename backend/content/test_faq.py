from django.test import TestCase
from rest_framework.test import APIClient

from content.faq_matching import best_faq
from content.models import FAQ


class FAQTests(TestCase):
    def setUp(self):
        self.refund = FAQ.objects.create(
            question="What is your refund policy?", keywords="refund, cancel, money back",
            answer="Refund terms are in our cancellation policy.", is_approved=True)
        FAQ.objects.create(question="Secret draft", keywords="refund", answer="Not approved.", is_approved=False)
        self.client_api = APIClient()

    def test_matches_keyword_variants(self):
        self.assertEqual(best_faq("I want to cancel my trip", FAQ.objects.filter(is_approved=True)), self.refund)
        self.assertEqual(best_faq("cancellation charges?", FAQ.objects.filter(is_approved=True)), self.refund)

    def test_unapproved_answers_are_never_returned(self):
        r = self.client_api.post("/api/faq/", {"question": "refund draft please"}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertNotIn("Not approved", str(r.data))

    def test_no_match_gives_fallback(self):
        r = self.client_api.post("/api/faq/", {"question": "do you sell cars"}, format="json")
        self.assertFalse(r.data["matched"])
        self.assertIn("consultant", r.data["message"])

    def test_match_returns_approved_answer(self):
        r = self.client_api.post("/api/faq/", {"question": "what is the refund?"}, format="json")
        self.assertTrue(r.data["matched"])
        self.assertEqual(r.data["answer"], "Refund terms are in our cancellation policy.")

    def test_short_question_rejected(self):
        r = self.client_api.post("/api/faq/", {"question": "a"}, format="json")
        self.assertEqual(r.status_code, 400)
