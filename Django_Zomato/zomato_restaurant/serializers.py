from rest_framework import serializers
from .models import *


class ZomatoRestaurantSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = "__all__"


class ZomatoRestaurantUpdatedProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = ["restaurant_name", "establish_date", "phone", "email", "Address", "city", "active",
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified", "joining_date"]


class ZomatoRestaurantSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = ["restaurant_name", "establish_date", "phone", "email", "Address", "city",
                  "state", "pincode", "password"]


class ZomatoRestaurantProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = ["restaurant_name", "establish_date", "phone", "email", "Address", "city",
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified", "joining_date"]


class Zomato_Restaurant_Notification_Serializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurantNotification
        fields = "__all__"
