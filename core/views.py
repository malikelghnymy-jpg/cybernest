from functools import wraps
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.cache import cache
from django.http import HttpResponse, Http404
from django.shortcuts import render, redirect
from .models import Assessment, QuizResult
from .quizzes import Q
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
            key = f"rl:{request.path}:{request.META.get('HTTP_X_REAL_IP', request.META.get('REMOTE_ADDR'))}"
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
    history = list(Assessment.objects.filter(user=request.user, kind="personal")[:10])
    latest = describe(history[0].score, history[0].gaps) if history else None
    best = {}
    for r in QuizResult.objects.filter(user=request.user):
        best[r.slug] = max(r.score, best.get(r.slug, 0))
    progress = [(Q[s][1], v) for s, v in best.items() if s in Q]
    return render(request, "dashboard.html", {"history": history, "latest": latest, "progress": progress, "total": len(Q)})

@limit
def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "title": "Create account"})

def learn(request):
    return render(request, "learn.html", {"items": [(slug, *item[:3]) for slug, item in Q.items()]})

def quiz(request, slug):
    if slug not in Q:
        raise Http404
    group, title, level, lesson, questions = Q[slug]
    rows = [{"text": t, "options": o, "answer": a, "why": w, "picked": request.POST.get(f"q{i}")} for i, (t, o, a, w) in enumerate(questions)]
    context = {"title": title, "lesson": lesson, "rows": rows}
    if request.method == "POST":
        if any(r["picked"] not in map(str, range(len(r["options"]))) for r in rows):
            context["error"] = "Answer every question."
        else:
            for r in rows:
                r["correct"] = int(r["picked"]) == r["answer"]
                r["right"] = r["options"][r["answer"]]
            context["score"] = round(100 * sum(r["correct"] for r in rows) / len(rows))
            if request.user.is_authenticated:
                QuizResult.objects.create(user=request.user, slug=slug, score=context["score"])
    return render(request, "quiz.html", context)

def pricing(request):
    return render(request, "pricing.html")
