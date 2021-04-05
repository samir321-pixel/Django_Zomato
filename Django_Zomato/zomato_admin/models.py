from django.db import models
from django.core.mail import send_mail
from phone_field import PhoneField
from localflavor.in_.models import INStateField
from djmoney.models.fields import MoneyField

from Django_Zomato.settings import SUPERUSER_EMAIL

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
class ZomatoAdmin(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, null=True, blank=True)
    unique_id = models.CharField(max_length=200, unique=True, editable=False, null=True, blank=True)
    first_name = models.CharField(max_length=200, unique=True)
    middle_name = models.CharField(max_length=200, blank=True)
    last_name = models.CharField(max_length=200)
    DOB = models.DateField()
    gender = models.CharField(max_length=10, choices=gender_choices)
    phone = PhoneField(blank=False, unique=True)
    alt_phone = PhoneField(blank=False)
    email = models.EmailField(unique=True)
    profile_photo = models.ImageField(upload_to="media/Zomato_Admins/image")
    active = models.BooleanField(default=True)
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    id_proof = models.CharField(max_length=30, choices=id_proof)
    id_proof_file = models.FileField(upload_to="media/Zomato_Admins/id_proof_file")
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password = models.CharField(max_length=300, unique=True, null=True, blank=True, editable=False)
    qr_code = models.ImageField(upload_to='media/Zomato_Admins/qr_codes', blank=True)

    def __str__(self):
        return "{} {} {}".format(self.unique_id, self.first_name, self.password)


class ZomatoAdminNotification(models.Model):
    zomato_admin = models.ForeignKey(ZomatoAdmin, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)

    def admin_register(self, zomato_admin, zomato_admin_name, email, from_email):
        subject = "Registration Successful"
        message = "Hi {}, your registration is successful admin.".format(
            zomato_admin)
        ZomatoAdminNotification.objects.create(zomato_admin=zomato_admin, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_admin/{}.txt'.format(zomato_admin), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_admin_name, e))
            f.close()

    def admin_activated(self, zomato_admin, zomato_admin_name, email, from_email):
        subject = "Activated Successful"
        message = "Hi {}, your account is successfully activated.".format(
            zomato_admin)
        ZomatoAdminNotification.objects.create(zomato_admin=zomato_admin, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_admin/{}.txt'.format(zomato_admin), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_admin_name, e))
            f.close()

    def admin_deactivated(self, zomato_admin, zomato_admin_name, email, from_email):
        subject = "Accound Deactivated"
        message = "Hi {}, your account is deactivated. Thank you for your service".format(
            zomato_admin)
        ZomatoAdminNotification.objects.create(zomato_admin=zomato_admin, message=message)
        try:
            send_mail(subject, message, from_email, [email])
        except Exception as e:
            f = open('logs/zomato_admin/{}.txt'.format(zomato_admin), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(zomato_admin_name, e))
            f.close()


class ZomatoSuperuserNotification(models.Model):
    admin = models.ForeignKey(ZomatoAdmin, on_delete=models.CASCADE, null=True, blank=True)
    restaurant = models.ForeignKey("zomato_restaurant.ZomatoRestaurant", on_delete=models.CASCADE, null=True,
                                   blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)

    def __str__(self):
        return str(self.admin)

    def superuser_notice(self, admin_name, from_email, admin):
        subject = "Admin Added"
        message = "Hi Samir, New Admin {} has been added to zomato organization.".format(admin_name)
        ZomatoSuperuserNotification.objects.create(admin=admin, message=message)
        try:
            send_mail(subject, message, from_email, [SUPERUSER_EMAIL])
        except Exception as e:
            f = open('logs/zomato_superuser/{}.txt'.format(admin_name), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(SUPERUSER_EMAIL, e))
            f.close()

    def restaurant_activated(self, restaurant, from_email, resturant_name, admin, admin_name):
        subject = "Resturant Activated"
        message = "Hi Samir, New Resturant {} has been activated to zomato organization by {}.".format(resturant_name,
                                                                                                       admin_name)
        ZomatoSuperuserNotification.objects.create(admin=admin, restaurant=restaurant, message=message)
        try:
            send_mail(subject, message, from_email, [SUPERUSER_EMAIL])
        except Exception as e:
            f = open('logs/zomato_superuser/{}.txt'.format(admin_name), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(SUPERUSER_EMAIL, e))
            f.close()

    def restaurant_deactivated(self, restaurant, from_email, resturant_name, admin, admin_name):
        subject = "Resturant Activated"
        message = "Hi Samir, Resturant {} has been deactivated to zomato organization by {}.".format(resturant_name,
                                                                                                     admin_name)
        ZomatoSuperuserNotification.objects.create(admin=admin, restaurant=restaurant, message=message)
        try:
            send_mail(subject, message, from_email, [SUPERUSER_EMAIL])
        except Exception as e:
            f = open('logs/zomato_superuser/{}.txt'.format(admin_name), 'w+')
            f.write("Failed to send Mail to {}  {}.".format(SUPERUSER_EMAIL, e))
            f.close()
