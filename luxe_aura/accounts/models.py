from django.contrib.auth.models import AbstractUser, Group
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True)
    is_customer = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)  # or use Groups/Permissions

class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=120)
    line1 = models.CharField(max_length=200)
    line2 = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=80)
    state = models.CharField(max_length=80)
    country = models.CharField(max_length=2)  # ISO code
    postal_code = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20)
    is_default = models.BooleanField(default=False)

# Create your models here.
