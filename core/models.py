from django.conf import settings
from django.db import models
class Assessment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField()
    kind = models.CharField(max_length=10, default="personal")
    gaps = models.JSONField(default=list)
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created", "-id"]

class QuizResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    slug = models.CharField(max_length=30)
    score = models.PositiveSmallIntegerField()
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created", "-id"]

class ServiceRequest(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField(max_length=1000)
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} ({self.email})"
