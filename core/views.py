from functools import wraps
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.cache import cache
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Assessment
from .questions import QUESTIONS, ANSWERS, evaluate, risk

def csp(get_response):
    def middleware(request):
        response = get_response(request)
        response["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'"
        return response
    return middleware

def limit(view):
    """10 POSTs per IP per path in 5 minutes (per process)."""
    @wraps(view)
    def wrapped(request, *a, **kw):
        if request.method == "POST":
            key = f"rl:{request.path}:{request.META.get('REMOTE_ADDR')}"
            cache.add(key, 0, 300)
            if cache.incr(key) > 10:
                return HttpResponse("Too many attempts. Try again in 5 minutes.", status=429)
        return view(request, *a, **kw)
    return wrapped

def home(request):
    return render(request, "home.html")

def describe(score, gaps):
    return {"score": score, "risk": risk(score), "advice": [(q[1], q[3]) for k in gaps for q in QUESTIONS if q[0] == k]}

def assess(request):
    context = {"questions": QUESTIONS, "answers": ANSWERS}
    if request.method == "POST":
        result = evaluate(request.POST)
        if result:
            if request.user.is_authenticated:
                Assessment.objects.create(user=request.user, score=result[0], gaps=result[1])
            return render(request, "result.html", describe(*result))
        context["error"] = "Answer all eight questions to get your score."
    return render(request, "assess.html", context)

@login_required
def dashboard(request):
    history = list(Assessment.objects.filter(user=request.user)[:10])
    latest = describe(history[0].score, history[0].gaps) if history else None
    return render(request, "dashboard.html", {"history": history, "latest": latest})

@limit
def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "title": "Create account"})
