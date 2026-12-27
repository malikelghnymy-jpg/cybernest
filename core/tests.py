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

@override_settings(SECURE_SSL_REDIRECT=False)
class Learn(TestCase):
    def test_every_module_scores_and_saves(self):
        from .quizzes import Q
        self.client.force_login(User.objects.create_user("lee", password="x"))
        for slug, item in Q.items():
            url = f"/learn/{slug}/"
            self.assertEqual(self.client.get(url).status_code, 200)
            answers = {f"q{i}": str(q[2]) for i, q in enumerate(item[4])}
            self.assertContains(self.client.post(url, answers), "100%")
        self.assertContains(self.client.get("/dashboard/"), f"{len(Q)} of {len(Q)}")
        self.assertContains(self.client.post("/learn/phishing/", {}), "Answer every question")
        for url in ("/learn/", "/pricing/"):
            self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get("/learn/nope/").status_code, 404)

@override_settings(SECURE_SSL_REDIRECT=False)
class Business(TestCase):
    def test_report_ownership_and_contact(self):
        from .business import BUSINESS
        from .models import ServiceRequest
        self.client.force_login(User.objects.create_user("a", password="x"))
        self.client.post("/business/", {q[0]: "0" for q in BUSINESS})
        pk = Assessment.objects.get().pk
        self.assertContains(self.client.get("/business/"), "0/100")
        self.assertTrue(self.client.get(f"/report/{pk}/").content.startswith(b"%PDF"))
        self.assertContains(self.client.get("/dashboard/"), "No assessments yet")
        self.client.force_login(User.objects.create_user("b", password="x"))
        self.assertEqual(self.client.get(f"/report/{pk}/").status_code, 404)
        self.client.post("/contact/", {"name": "N", "email": "n@example.com", "message": "Help"})
        self.assertEqual(ServiceRequest.objects.count(), 1)
        self.assertEqual(self.client.get("/admin/login/").status_code, 200)
