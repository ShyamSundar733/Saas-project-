from django.db import models
from core.models import User

class Agency(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=100, default='India')
    industry = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='owned_agency')

    # Subscription fields
    PLAN_GENERAL = 'GENERAL'
    PLAN_PRO = 'PRO'
    PLAN_PREMIUM = 'PREMIUM'

    PLAN_CHOICES = [
        (PLAN_GENERAL, 'General Plan'),
        (PLAN_PRO, 'Pro Plan'),
        (PLAN_PREMIUM, 'Premium Plan'),
    ]

    plan = models.CharField(max_length=20, choices=PLAN_CHOICES, default=PLAN_GENERAL)
    stripe_subscription_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name
