from datetime import timedelta

from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from trust.models import CallBooking, CallSlot, Consultant, Review


class ReviewTests(TestCase):
    def setUp(self):
        self.api = APIClient()

    def valid(self, **kw):
        data = {"author_name": "Ravi K", "rating": 5, "text": "Great family trip, everything was planned well.",
                "consent_publish": True, "trip": "Kerala"}
        data.update(kw)
        return data

    def test_new_review_is_pending_and_not_public(self):
        r = self.api.post("/api/reviews/", self.valid(), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Review.objects.get().status, Review.Status.PENDING)
        self.assertEqual(self.api.get("/api/reviews/").json(), [])

    def test_only_approved_reviews_with_consent_are_listed(self):
        Review.objects.create(author_name="A", rating=4, text="Good service here.", consent_publish=True,
                              status=Review.Status.APPROVED)
        Review.objects.create(author_name="B", rating=5, text="Lovely trip overall.", consent_publish=False,
                              status=Review.Status.APPROVED)
        names = [r["author_name"] for r in self.api.get("/api/reviews/").json()]
        self.assertEqual(names, ["A"])

    def test_consent_required(self):
        r = self.api.post("/api/reviews/", self.valid(consent_publish=False), format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("consent_publish", r.data)

    def test_honeypot_is_silently_accepted_but_not_saved(self):
        r = self.api.post("/api/reviews/", self.valid(website="http://spam.example"), format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Review.objects.count(), 0)


class CallBookingTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.consultant = Consultant.objects.create(name="Asik", show_on_site=True)
        self.slot = CallSlot.objects.create(consultant=self.consultant,
                                            starts_at=timezone.now() + timedelta(days=2))

    def book(self, **kw):
        data = {"slot_id": self.slot.pk, "name": "Guest One", "whatsapp_number": "+91 98765 43210",
                "consent_followup": True}
        data.update(kw)
        return self.api.post("/api/book-call/", data, format="json")

    def test_slot_is_listed_then_removed_after_booking(self):
        self.assertEqual(len(self.api.get("/api/call-slots/").json()), 1)
        self.assertEqual(self.book().status_code, 201)
        self.assertEqual(self.api.get("/api/call-slots/").json(), [])
        self.assertEqual(CallBooking.objects.get().whatsapp_number, "919876543210")

    def test_double_booking_is_refused(self):
        self.assertEqual(self.book().status_code, 201)
        second = self.book(name="Guest Two")
        self.assertEqual(second.status_code, 409)
        self.assertEqual(CallBooking.objects.count(), 1)

    def test_past_slot_refused(self):
        self.slot.starts_at = timezone.now() - timedelta(hours=1)
        self.slot.save()
        self.assertEqual(self.book().status_code, 409)

    def test_consent_required(self):
        self.assertEqual(self.book(consent_followup=False).status_code, 400)

    def test_hidden_consultant_slots_not_bookable(self):
        self.consultant.show_on_site = False
        self.consultant.save()
        self.assertEqual(self.book().status_code, 404)
