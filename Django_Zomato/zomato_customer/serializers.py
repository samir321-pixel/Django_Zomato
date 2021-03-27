from rest_framework import serializers
from .models import *


class ZomatoCustomerSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomer
        fields = "__all__"


class ZomatoCustomerSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomer
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password"]


class ZomatoCustomerProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomer
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password" "updated_at", "created_at", "get_notified", "active"]


class Zomato_Customer_Notification(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomer
        fields = "__all__"


class Zomato_Customer_Profile(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomer
        fields = "__all__"
