from io import BytesIO
from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from .models import Assessment, ServiceRequest
from .questions import QUESTIONS, ANSWERS, risk
from .views import limit

# Listed in priority order: (key, topic, question, recommendation)
BUSINESS = [
 ("b_mfa","Accounts","Is MFA required on business email and admin accounts?","Require MFA for all staff, starting with administrators."),
 ("b_backup","Backups","Are backups kept separately and restore-tested?","Keep an isolated backup and test restores on a schedule."),
 ("b_updates","Patching","Are devices and servers updated promptly?","Set an owner and a deadline for security updates."),
 ("b_access","Access","Is access removed the day someone leaves?","Use an offboarding checklist and review access regularly."),
 ("b_training","Training","Do employees receive phishing awareness training?","Have staff complete the phishing and social engineering modules."),
 ("b_incident","Incidents","Is there a written plan for a security incident?","Write down who to call, what to isolate and how to recover."),
]

@login_required
def business(request):
    context = {"questions": BUSINESS, "answers": ANSWERS}
    if request.method == "POST":
        data = {q[0]: request.POST.get(q[0]) for q in BUSINESS}
        if all(v in ("0","1","2") for v in data.values()):
            score = round(sum(map(int, data.values())) * 100 / (2 * len(BUSINESS)))
            Assessment.objects.create(user=request.user, kind="business", score=score, gaps=[k for k, v in data.items() if v != "2"])
            return redirect("business")
        context["error"] = "Answer every question."
    context["history"] = Assessment.objects.filter(user=request.user, kind="business")[:10]
    return render(request, "business.html", context)

@login_required
def report(request, pk):
    a = get_object_or_404(Assessment, pk=pk, user=request.user)  # only your own reports
    bank = BUSINESS if a.kind == "business" else QUESTIONS
    styles, buffer = getSampleStyleSheet(), BytesIO()
    story = [Paragraph(f"CYBERNEST {a.kind} awareness report", styles["Title"]),
             Paragraph(f"Date: {a.created:%d %B %Y} (UTC). Score: {a.score}/100. {risk(a.score)}.", styles["Normal"]),
             Paragraph("Based only on questionnaire answers. This is not a technical security audit.", styles["Italic"]),
             Spacer(1, 12), Paragraph("Checklist, in order of priority", styles["Heading2"])]
    order = a.gaps if a.kind == "personal" else [q[0] for q in bank if q[0] in a.gaps]
    by_key = {q[0]: q for q in bank}
    story += [Paragraph(f"[ ] {by_key[k][1]}: {by_key[k][3]}", styles["Normal"]) for k in order] or [Paragraph("No gaps reported.", styles["Normal"])]
    SimpleDocTemplate(buffer).build(story)
    response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="cybernest-{a.kind}-report.pdf"'
    return response

class RequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ["name", "email", "message"]

@limit
def contact(request):
    form = RequestForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Your request was saved.")
        return redirect("contact")
    return render(request, "form.html", {"form": form, "title": "Send request"})
