from rest_framework import serializers
from .models import *


class ZomatoRestaurantSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = "__all__"


class ZomatoRestaurantSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password"]


class ZomatoRestaurantProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password" ,"updated_at", "created_at", "get_notified"]


# class Zomato_Restaurant_Notification(serializers.ModelSerializer):
#     class Meta:
#         model = ZomatoRestaurant
#         fields = "__all__"


class Zomato_Restaurant_Profile(serializers.ModelSerializer):
    class Meta:
        model = ZomatoRestaurant
        fields = "__all__"
