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
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified"]


class Zomato_Customer_Notification_Serializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoCustomerNotification
        fields = "__all__"
