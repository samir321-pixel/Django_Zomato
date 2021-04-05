from rest_framework import serializers
from .models import *


class ZomatoAdminSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        exclude = ('get_notified',)


class ZomatoAdminUpdateSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        exclude = ('get_notified', 'profile_photo', 'id_proof', 'qr_code', 'password', 'id_proof_file')


class ZomatoAdminSignInSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        fields = ["first_name", "last_name", "middle_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "profile_photo", "id_proof", "id_proof_file"]


class ZomatoAdminProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdmin
        fields = ["first_name", "last_name", "DOB", "gender", "phone", "email", "Address", "city",
                  "state", "pincode", "password", "updated_at", "created_at", "get_notified"]


class Zomato_Admin_Notification_Serializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoAdminNotification
        fields = "__all__"


class Zomato_Superuser_Notification_Serializers(serializers.ModelSerializer):
    class Meta:
        model = ZomatoSuperuserNotification
        fields = "__all__"
