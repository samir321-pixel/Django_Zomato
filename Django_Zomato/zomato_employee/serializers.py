from rest_framework import serializers
from .models import *


class ZomatoEmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        mode = Zomato_Employee
        fields = "__all__"
