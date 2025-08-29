from django.db import models
from django.conf import settings

class Company(models.Model):
    name = models.CharField(max_length=120)
    website = models.URLField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self): return self.name

class Job(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='jobs')
    title = models.CharField(max_length=120)
    description = models.TextField()
    skills = models.CharField(max_length=255)  # comma-separated for v1
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=50, default='Full-time')  # v1
    created_at = models.DateTimeField(auto_now_add=True)
