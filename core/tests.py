from django.test import TestCase, override_settings
from django.core.cache import cache
from django.contrib.auth.models import User
from .models import Assessment
from .questions import QUESTIONS
@override_settings(SECURE_SSL_REDIRECT=False)
class Flow(TestCase):
    def setUp(self): cache.clear()
    def answers(self, v): return {q[0]: v for q in QUESTIONS}
    def test_register_assess_history_logout_login(self):
        pw = "Long-test-pass-9431"
        self.assertRedirects(self.client.post("/register/", {"username":"sam","password1":pw,"password2":pw}), "/dashboard/")
        self.assertNotEqual(User.objects.get().password, pw)
        self.assertContains(self.client.post("/assessment/", self.answers("1")), "Moderate risk")
        self.assertContains(self.client.get("/dashboard/"), "50/100")
        self.client.post("/logout/")
        self.assertEqual(self.client.get("/dashboard/").status_code, 302)
        self.assertRedirects(self.client.post("/login/", {"username":"sam","password":pw}), "/dashboard/")
    def test_anonymous_and_invalid(self):
        self.assertContains(self.client.post("/assessment/", self.answers("2")), "100")
        self.assertContains(self.client.post("/assessment/", self.answers("9")), "Answer all eight")
        self.assertEqual(Assessment.objects.count(), 0)
    def test_pages_headers_and_limit(self):
        for url in ("/", "/assessment/", "/login/", "/register/"):
            self.assertIn("Content-Security-Policy", self.client.get(url))
        codes = [self.client.post("/login/", {}).status_code for _ in range(11)]
        self.assertEqual(codes[-1], 429)
