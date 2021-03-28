from django.db import models
from django.core.mail import send_mail
from phone_field import PhoneField
from localflavor.in_.models import INStateField
from djmoney.models.fields import MoneyField


# Create your models here.
class ZomatoRestaurant(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, null=True, blank=True)
    restaurant_name = models.CharField(max_length=200, unique=True)
    DOB = models.DateField()
    phone = PhoneField(blank=False, unique=True)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to="media/Zomato_Restaurant/image")
    active = models.BooleanField(default=False)
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    joining_date = models.DateField(auto_now=True)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300)
    qr_code = models.ImageField(upload_to='media/zomato_restaurant/qr_codes', blank=True)

    def __str__(self):
        return "{} {}".format(self.user, self.restaurant_name)
