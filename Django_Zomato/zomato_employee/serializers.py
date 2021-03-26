from rest_framework import serializers
from .models import *


class ZomatoEmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = "__all__"


class ZomatoEmployeeSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = ["first_name", "last_name",]


class Zomato_Employee_Notification(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployeeNotification
        fields = "__all__"


class Zomato_Employee_Profile(serializers.ModelSerializer):
    class Meta:
        model = ZomatoEmployee
        fields = "__all__"
