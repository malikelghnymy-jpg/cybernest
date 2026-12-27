from django.conf import settings
from django.db import models
class Assessment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField()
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
