from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Membership(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    PLAN_CHOICES = [
        ('Basic', 'Basic'),
        ('Pro', 'Pro'),
        ('Elite', 'Elite'),
    ]

    DURATION_CHOICES = [
        ('1 Month', '1 Month'),
        ('3 Months', '3 Months'),
        ('6 Months', '6 Months'),
    ]

    plan = models.CharField(max_length=20, choices=PLAN_CHOICES)
    duration = models.CharField(max_length=20, choices=DURATION_CHOICES)
    start_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username