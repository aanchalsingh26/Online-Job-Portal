from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (('SEEKER','Seeker'),('EMPLOYER','Employer'),('ADMIN','Admin'))
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='SEEKER')
    skills = models.TextField(blank=True)
