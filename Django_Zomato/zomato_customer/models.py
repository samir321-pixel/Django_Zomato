from django.db import models
from django.core.mail import send_mail
from phone_field import PhoneField
from localflavor.in_.models import INStateField
from djmoney.models.fields import MoneyField

# Create your models here.
gender_choices = (
    ("Male", "Male"),
    ("Female", "Female"),
    ("Other", "Other"),
)


class ZomatoCustomer(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=200, unique=True)
    middle_name = models.CharField(max_length=200, blank=True)
    last_name = models.CharField(max_length=200)
    DOB = models.DateField()
    gender = models.CharField(max_length=10, choices=gender_choices)
    phone = PhoneField(blank=False, unique=True)
    email = models.EmailField(unique=True)
    active = models.BooleanField(default=True)
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300)
    qr_code = models.ImageField(upload_to='media/zomato_customer/qr_codes', blank=True)

    def __str__(self):
        return "{} {}".format(self.user, self.email)


class ZomatoCustomerNotification(models.Model):
    zomato_customer = models.ForeignKey(ZomatoCustomer, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)

    def customer_register(self, zomato_customer, zomato_customer_name, email, from_email):
        subject = "Registration Successful"
        message = "Hi {}, your registration is successful now you can log in.".format(zomato_customer_name)
        ZomatoCustomerNotification.objects.create(zomato_customer=zomato_customer, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_customer/{}.txt'.format(zomato_customer_name), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_customer_name, e))
            f.close()
