from django.db import models
from django.core.mail import send_mail
from phone_field import PhoneField
from localflavor.in_.models import INStateField
import uuid


# Create your models here.
class ZomatoRestaurant(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, null=True, blank=True)
    restaurant_name = models.CharField(max_length=200, unique=True)
    restaurant_id = models.CharField(unique=True, editable=False, blank=True, null=True, max_length=20)
    phone = PhoneField(blank=False, unique=True)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to="media/Zomato_Restaurant/image")
    active = models.BooleanField(default=False)
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    establish_date = models.DateField(auto_now=False)
    pincode = models.PositiveIntegerField(default=0)
    joining_date = models.DateField(auto_now=True)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300)
    rating = models.IntegerField(default=0)
    qr_code = models.ImageField(upload_to='media/zomato_restaurant/qr_codes', blank=True)

    def __str__(self):
        return "{} {}".format(self.user, self.restaurant_name)


class ZomatoRestaurantNotification(models.Model):
    zomato_restaurant = models.ForeignKey(ZomatoRestaurant, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)

    def __str__(self):
        return str(self.zomato_restaurant)

    def restaurant_register(self, zomato_restaurant, zomato_restaurant_name, email, from_email):
        subject = "Registration Successful"
        message = "Hi {}, your registration is successful we will review your restaurant soon and get back to you.".format(
            zomato_restaurant_name)
        ZomatoRestaurantNotification.objects.create(zomato_restaurant=zomato_restaurant, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_restaurant/{}.txt'.format(zomato_restaurant), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_restaurant_name, e))
            f.close()

    def restaurant_activated(self, zomato_restaurant, zomato_restaurant_name, email, from_email, restaurant_id):
        subject = "Activated Successfully"
        message = "Hi {}, your restaurant is successfully activated. You can log in Now for Further Process. Here is your id {}.".format(
            zomato_restaurant_name,
            restaurant_id)
        ZomatoRestaurantNotification.objects.create(zomato_restaurant=zomato_restaurant, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_restaurant/{}.txt'.format(zomato_restaurant), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_restaurant_name, e))
            f.close()

    def restaurant_deactivated(self, zomato_restaurant, zomato_restaurant_name, email, from_email, restaurant_id):
        subject = "Restaurant Deactivated"
        message = "Hi {}, your restaurant is deactivated as you have didnt follow rules and regulations. please contact to zomato admins.".format(
            zomato_restaurant_name)
        ZomatoRestaurantNotification.objects.create(zomato_restaurant=zomato_restaurant, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_restaurant/{}.txt'.format(zomato_restaurant), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_restaurant_name, e))
            f.close()
