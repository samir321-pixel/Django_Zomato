from django.db import models
from django.db import models
from django.core.mail import send_mail
from phone_field import PhoneField
from localflavor.in_.models import INStateField
from djmoney.models.fields import MoneyField
from Django_Zomato.settings import SUPERUSER_EMAIL
from django.core.validators import MinValueValidator, MaxValueValidator

id_proof = (
    ("Aadhar Card", "Aadhar Card"),
    ("Pan Card", "Pan Card"),
)
gender_choices = (
    ("Male", "Male"),
    ("Female", "Female"),
    ("Other", "Other"),
)


# Create your models here.
class Zomato_Delivery_Service(models.Model):
    user = models.OneToOneField("users.User", on_delete=models.CASCADE, null=True, blank=True)
    unique_id = models.CharField(max_length=200, unique=True, editable=False, null=True, blank=True)
    service_name = models.CharField(max_length=200, unique=True)
    establish_date = models.DateField()
    phone = PhoneField(blank=False, unique=True)
    alt_phone = PhoneField(blank=False)
    email = models.EmailField(unique=True)
    profile_photo = models.ImageField(upload_to="media/Zomato_Delivery_Service/image")
    active = models.BooleanField(default=False)
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    rating = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(5)])
    certificates = models.FileField(upload_to="media/Zomato_Delivery_Service/certificates")
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300, unique=True, null=True, blank=True, editable=False)
    qr_code = models.ImageField(upload_to='media/Zomato_Delivery_Service/qr_codes', blank=True)

    def __str__(self):
        return "{} {} {}".format(self.unique_id, self.service_name, self.password)


class Zomato_Delivery_Service_Notification(models.Model):
    zomato_delivery_service = models.ForeignKey(Zomato_Delivery_Service, on_delete=models.CASCADE, null=True,
                                                blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)

    def delivery_service_register(self, zomato_delivery_service, zomato_delivery_service_name, email, from_email):
        subject = "Registration Successful"
        message = "Hi {}, Thanks for registering in Zomato Delivery Service. we will soon investigate your profile".format(
            zomato_delivery_service_name)
        Zomato_Delivery_Service_Notification.objects.create(zomato_delivery_service=zomato_delivery_service,
                                                            message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_delivery_service/{}.txt'.format(zomato_delivery_service_name), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_delivery_service_name, e))
            f.close()


class Zomato_Delivery_Service_Boy(models.Model):
    user = models.OneToOneField("users.User", on_delete=models.CASCADE, null=True, blank=True)
    unique_id = models.CharField(max_length=200, unique=True, editable=False, null=True, blank=True)
    delivery_service = models.ForeignKey(Zomato_Delivery_Service, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=200)
    middle_name = models.CharField(max_length=200, blank=True)
    last_name = models.CharField(max_length=200)
    DOB = models.DateField()
    gender = models.CharField(max_length=10, choices=gender_choices)
    phone = PhoneField(blank=False, unique=True)
    email = models.EmailField(unique=True)
    active = models.BooleanField(default=False)
    profile_photo = models.ImageField(upload_to="media/Zomato_Delivery_Service_Boy/profile")
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300, editable=False)
    qr_code = models.ImageField(upload_to='media/Zomato_Delivery_Service_Boy/qr_codes', blank=True)

    def __str__(self):
        return "{} {}".format(self.user, self.email)
