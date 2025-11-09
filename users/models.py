# backend/users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ("Admin", "Admin"),
        ("Employee", "Employee"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="Employee")
    designation = models.CharField(max_length=100, blank=True, null=True)
    join_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
