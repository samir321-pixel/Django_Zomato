from rest_framework import serializers
from .models import *


class Zomato_Delivery_Service_SignUP_Serializers(serializers.ModelSerializer):
    class Meta:
        model = Zomato_Delivery_Service
        fields = "__all__"
