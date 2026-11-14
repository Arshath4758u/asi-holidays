from datetime import timedelta
from io import StringIO

from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from enquiries.models import Enquiry
from enquiries.permissions import can_see_all, scoped


def make(name="Guest", **kw):
    return Enquiry.objects.create(name=name, whatsapp_number="9876543210", **kw)


class PipelineTests(TestCase):
    def test_status_change_records_time_and_follow_up_date(self):
        e = make()
        created_at = e.status_changed_at  # set when the lead is created
        self.assertIsNotNone(created_at)
        e.status = Enquiry.Status.CONTACTED
        e.save()
        self.assertGreaterEqual(e.status_changed_at, created_at)
        self.assertEqual(e.next_follow_up, timezone.localdate() + timedelta(days=2))

    def test_booked_lead_gets_no_follow_up(self):
        e = make(status=Enquiry.Status.WON)
        self.assertIsNone(e.next_follow_up)

    def test_follow_up_due_only_for_open_leads(self):
        e = make(status=Enquiry.Status.QUOTED)
        e.next_follow_up = timezone.localdate() - timedelta(days=1)
        e.save()
        self.assertTrue(e.follow_up_due)
        e.status = Enquiry.Status.LOST
        e.save()
        self.assertFalse(e.follow_up_due)

    def test_follow_up_due_command(self):
        e = make(status=Enquiry.Status.CONTACTED)
        e.next_follow_up = timezone.localdate() - timedelta(days=1)
        e.save()
        out = StringIO()
        call_command("follow_up_due", stdout=out)
        self.assertIn("1 follow-up(s) due", out.getvalue())
        self.assertIn("Guest", out.getvalue())


class StaffScopeTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("owner", password="x")
        Group.objects.get_or_create(name="Owner")[0].user_set.add(self.owner)
        self.staff_a = User.objects.create_user("a", password="x", is_staff=True)
        self.staff_b = User.objects.create_user("b", password="x", is_staff=True)
        self.lead_a = make("Lead A", assigned_to=self.staff_a)
        self.lead_b = make("Lead B", assigned_to=self.staff_b)
        self.unassigned = make("Unassigned")

    def test_owner_sees_everything(self):
        self.assertTrue(can_see_all(self.owner))
        self.assertEqual(scoped(Enquiry.objects.all(), self.owner).count(), 3)

    def test_staff_sees_only_their_leads(self):
        self.assertFalse(can_see_all(self.staff_a))
        names = list(scoped(Enquiry.objects.all(), self.staff_a).values_list("name", flat=True))
        self.assertEqual(names, ["Lead A"])

    def test_superuser_counts_as_owner(self):
        su = User.objects.create_superuser("root", "r@example.com", "x")
        self.assertTrue(can_see_all(su))
