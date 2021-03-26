from django.db import models

from phone_field import PhoneField
from localflavor.in_.models import INStateField
from djmoney.models.fields import MoneyField

# Create your models here.
gender_choices = (
    ("Male", "Male"),
    ("Female", "Female"),
    ("Other", "Other"),
)
id_proof = (
    ("Aadhar Card", "Aadhar Card"),
    ("Pan Card", "Pan Card"),
)


class ZomatoEmployee(models.Model):
    user = models.ForeignKey("users.User", on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=200, unique=True)
    middle_name = models.CharField(max_length=200, blank=True)
    last_name = models.CharField(max_length=200)
    DOB = models.DateField()
    gender = models.CharField(max_length=10, choices=gender_choices)
    phone = PhoneField(blank=False, unique=True)
    alt_phone = PhoneField(blank=False)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to="media/Zomato_EmployeeImage/image")
    active = models.BooleanField(default=True)
    Address = models.CharField(max_length=200)
    city = models.CharField(max_length=20)
    state = INStateField(null=True, blank=True)
    pincode = models.PositiveIntegerField(default=0)
    id_proof = models.CharField(max_length=30, choices=id_proof)
    id_proof_file = models.FileField(upload_to="media/Zomato_Employee/id_proof_file")
    resume = models.FileField(upload_to="media/Zomato_Employee/Resume")
    joining_date = models.DateField(auto_now=True)
    salary = MoneyField(default=0, default_currency='INR', max_digits=11, null=True, blank=True)
    salary_due_date = models.DateField(blank=True, null=True)
    releasing_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    get_notified = models.BooleanField(default=True)
    password=models.CharField(max_length=300)
    qr_code = models.ImageField(upload_to='media/zomato_employee/qr_codes', blank=True)

    def __str__(self):
        return "{} {}".format(self.user, self.salary)


class ZomatoEmployeeNotification(models.Model):
    zomato_employee = models.ForeignKey(ZomatoEmployee, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    seen = models.BooleanField(default=False)
