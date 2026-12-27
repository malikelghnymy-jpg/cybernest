from django.urls import path
from django.contrib.auth import views as auth
from core import views as v
urlpatterns = [
    path("", v.home, name="home"),
    path("assessment/", v.assess, name="assess"),
    path("learn/", v.learn, name="learn"),
    path("learn/<slug:slug>/", v.quiz, name="quiz"),
    path("pricing/", v.pricing, name="pricing"),
    path("dashboard/", v.dashboard, name="dashboard"),
    path("register/", v.register, name="register"),
    path("login/", v.limit(auth.LoginView.as_view(template_name="form.html", extra_context={"title": "Log in"})), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
