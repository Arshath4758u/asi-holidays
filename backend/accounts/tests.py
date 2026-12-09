from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from packages.models import Package

User = get_user_model()


class AccountTests(TestCase):
    def setUp(self):
        self.api = APIClient()
        self.pkg = Package.objects.create(title="Test Tour", slug="test-tour", destination="Dubai", region="international",
                                          category="holiday", duration_days=4, price_from=85, price_currency="KWD",
                                          summary="A test tour.", is_published=True)

    def register(self, email="guest@example.com", password="Tiger-River-Lamp-2026"):
        return self.api.post("/api/account/register/", {"name": "Guest", "email": email, "password": password}, format="json")

    def test_register_returns_token(self):
        r = self.register()
        self.assertEqual(r.status_code, 201)
        self.assertIn("token", r.json())

    def test_weak_password_refused(self):
        r = self.register(password="password")
        self.assertEqual(r.status_code, 400)
        self.assertIn("password", r.json())

    def test_duplicate_email_refused(self):
        self.register()
        self.assertEqual(self.register().status_code, 400)

    def test_login_and_wrong_password(self):
        self.register()
        self.assertEqual(self.api.post("/api/account/login/", {"email": "guest@example.com", "password": "Tiger-River-Lamp-2026"}, format="json").status_code, 200)
        self.assertEqual(self.api.post("/api/account/login/", {"email": "guest@example.com", "password": "wrong-password-here"}, format="json").status_code, 400)

    def test_account_pages_need_a_token(self):
        self.assertIn(self.api.get("/api/account/me/").status_code, (401, 403))
        self.assertIn(self.api.get("/api/account/saved/").status_code, (401, 403))

    def test_save_list_and_remove_trip(self):
        token = self.register().json()["token"]
        self.api.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.assertEqual(self.api.post("/api/account/saved/", {"slug": "test-tour"}, format="json").status_code, 201)
        self.assertEqual([t["slug"] for t in self.api.get("/api/account/saved/").json()], ["test-tour"])
        self.assertEqual(self.api.delete("/api/account/saved/test-tour/").status_code, 204)
        self.assertEqual(self.api.get("/api/account/saved/").json(), [])

    def test_logout_removes_token(self):
        token = self.register().json()["token"]
        self.api.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.api.post("/api/account/logout/")
        self.api.credentials()
        self.assertIn(self.api.get("/api/account/me/", HTTP_AUTHORIZATION=f"Token {token}").status_code, (401, 403))
