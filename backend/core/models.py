from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Role choices
    OWNER = 'OWNER'
    MANAGER = 'MANAGER'
    STAFF = 'STAFF'

    ROLE_CHOICES = [
        (OWNER, 'Agency Owner'),
        (MANAGER, 'Manager'),
        (STAFF, 'Staff'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=OWNER)
    # Link to agency will be defined in Agency model or here.
    # Usually it's better to have User -> Agency ForeignKey, but for multi-tenant,
    # if one user belongs to one agency, a FK on User is fine.
    # However, Agency model is in `agencies` app. To avoid circular imports, we can use string reference.
    agency = models.ForeignKey('agencies.Agency', on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')

    def __str__(self):
        return self.username
