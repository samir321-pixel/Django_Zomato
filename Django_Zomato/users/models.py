from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    is_admin = models.BooleanField(default=False)
    is_zomato_restaurant = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)
    is_zomato_employee = models.BooleanField(default=False)
    is_zomato_delivery_service = models.BooleanField(default=False)
