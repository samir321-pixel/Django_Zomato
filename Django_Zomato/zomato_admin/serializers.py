from rest_framework import serializers
from .models import *


class ZomatoAdminSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        fields = "__all__"


class ZomatoAdminSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password"]


class ZomatoAdminProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified"]


class Zomato_Admin_Notification(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdminNotification
        fields = "__all__"
