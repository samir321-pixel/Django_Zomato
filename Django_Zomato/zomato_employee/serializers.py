from rest_framework import serializers
from .models import *


class ZomatoEmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        mode = Zomato_Employee
        fields = "__all__"


class Zomato_Employee_Notification(serializers.ModelSerializer):
    class Meta:
        mode = ZomatoEmployeeSerializers
        fields = "__all__"


class Zomato_Employee_Profile(serializers.ModelSerializer):
    class Meta:
        mode = Zomato_Employee
        fields = "__all__"
