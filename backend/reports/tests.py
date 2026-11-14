from django.contrib.auth.models import Group, User
from django.test import TestCase

from enquiries.models import Enquiry


class ReportsTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("owner", password="x", is_staff=True)
        Group.objects.get_or_create(name="Owner")[0].user_set.add(self.owner)
        self.staff = User.objects.create_user("staffer", password="x", is_staff=True)
        Enquiry.objects.create(name="A", whatsapp_number="9876543210", destination="Kerala")

    def test_owner_sees_report(self):
        self.client.force_login(self.owner)
        r = self.client.get("/admin/reports/")
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Enquiries per week")

    def test_staff_without_owner_group_is_refused(self):
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get("/admin/reports/").status_code, 403)

    def test_anonymous_is_sent_to_login(self):
        self.assertEqual(self.client.get("/admin/reports/").status_code, 302)
