from rest_framework import serializers
from .models import *


class ZomatoEmployeeSerializers(serializers.ModelSerializer):
    salary = serializers.CharField(max_length=200)

    class Meta:
        model = ZomatoEmployee
        exclude = ('get_notified', 'password')


class ZomatoEmployeeUpdateSerializers(serializers.ModelSerializer):
    salary = serializers.CharField(max_length=200)

    class Meta:
        model = ZomatoEmployee
        exclude = ('get_notified', 'password')


class ZomatoEmployeeSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "alt_phone", "email", "image", "Address", "city",
                  "state", "pincode", "id_proof", "id_proof_file", "resume", "password"]


class ZomatoEmployeeProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "alt_phone", "email", "Address", "city",
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified", "active"]


class Zomato_Employee_Notification_Serializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployeeNotification
        fields = "__all__"


class Zomato_Employee_Profile(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = "__all__"
