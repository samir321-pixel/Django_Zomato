from django.shortcuts import render
from .models import *
from .serializers import *
from datetime import datetime
from rest_framework import generics, viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.filters import SearchFilter
import qrcode
from io import BytesIO
from django.core.files import File
from PIL import Image, ImageDraw
from users.models import User
from django.db import IntegrityError

from Django_Zomato.settings import EMAIL_HOST_USER

from .utils import Unique_Name, Unique_Password


class ManageAdminViewSets(generics.ListAPIView):
    queryset = ZomatoAdmin.objects.all().order_by('-created_at')
    serializer_class = ZomatoAdminSerializers
    permission_classes = (IsAuthenticated,)

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ManageAdminUpdateViewSets(generics.RetrieveUpdateAPIView):
    queryset = ZomatoAdmin.objects.all().order_by('-created_at')
    serializer_class = ZomatoAdminUpdateSerializers
    permission_classes = (IsAuthenticated,)
    lookup_field = "id"

    def retrieve(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            query = ZomatoAdmin.objects.get(id=self.kwargs["id"])
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            try:
                instance = ZomatoAdmin.objects.get(id=self.kwargs["id"])
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                if serializer.validated_data.get('active'):
                    serializer.save(updated_at=datetime.now(), active=True)
                    ZomatoAdminNotification.admin_activated(self=self, zomato_admin=instance,
                                                            zomato_admin_name=instance.first_name, email=instance.email,
                                                            from_email=EMAIL_HOST_USER)
                elif not serializer.validated_data.get('active'):
                    serializer.save(updated_at=datetime.now(), active=False)
                    ZomatoAdminNotification.admin_deactivated(self=self, zomato_admin=instance,
                                                              zomato_admin_name=instance.first_name,
                                                              email=instance.email,
                                                              from_email=EMAIL_HOST_USER)
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class CreateAdminViewSets(generics.CreateAPIView):
    queryset = ZomatoAdmin.objects.all().order_by('-created_at')
    serializer_class = ZomatoAdminSignInSerializers
    permission_classes = (IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            try:
                username = Unique_Name(self=self)
                password = Unique_Password(self=self)
                user = User.objects.create_user(username=username,
                                                last_name=self.request.data['last_name'],
                                                first_name=self.request.data['first_name'],
                                                password=password,
                                                email=self.request.data['email'],
                                                is_admin=True)
            except IntegrityError:
                return Response({"USER_EXISTS": "User already exists with this phone number"},
                                status=status.HTTP_406_NOT_ACCEPTABLE)
            serializer = self.get_serializer(data=self.request.data)
            if serializer.is_valid(raise_exception=True):
                data = serializer.save(user=user, active=True, unique_id=username, password=password)
                try:
                    query = ZomatoAdmin.objects.get(user=user)
                    qrcode_img = qrcode.make(username + "zomato_admin")
                    canvas = Image.new('RGB', (290, 290), 'white')
                    draw = ImageDraw.Draw(canvas)
                    canvas.paste(qrcode_img)
                    username = username
                    fname = f'zomato_code-{username}' + '.png'
                    buffer = BytesIO()
                    canvas.save(buffer, 'PNG')
                    query.qr_code.save(fname, File(buffer), save=True)
                    canvas.close()
                except Exception as e:
                    f = open('logs/zomato_admin/{}.txt'.format(self.request.data['first_name']), 'w+')
                    f.write("Failed to create QR code for  {}.".format(e))
                    f.close()
                ZomatoSuperuserNotification.superuser_notice(admin_name=data.first_name, from_email=EMAIL_HOST_USER,
                                                             self=self, admin=data)
                ZomatoAdminNotification.admin_register(self=self, zomato_admin=data,
                                                       zomato_admin_name=data.first_name,
                                                       email=data.email, from_email=EMAIL_HOST_USER)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                f = open('logs/zomato_admin/{}.txt'.format(self.request.data['first_name']), 'w+')
                f.write("Failed to create admin for {}.".format(self.request.data['first_name']))
                f.close()
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoAdminProfile(generics.ListAPIView, generics.UpdateAPIView):
    queryset = ZomatoAdmin.objects.all()
    serializer_class = ZomatoAdminProfileSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_admin:
            query = ZomatoAdmin.objects.get(user=self.request.user)
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_admin:
            try:
                instance = ZomatoAdmin.objects.get(user=self.request.user)
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                serializer.save(updated_at=datetime.now())
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoAdminNotificationViewsets(generics.ListAPIView):
    queryset = ZomatoAdminNotification.objects.all()
    serializer_class = Zomato_Admin_Notification_Serializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_admin:
            admin_query = ZomatoAdmin.objects.get(user=self.request.user)
            query = ZomatoAdminNotification.objects.get(zomato_admin=admin_query)
            query.seen = True
            query.save()
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoSuperuserNotificationViewsets(generics.ListAPIView):
    queryset = ZomatoSuperuserNotification.objects.all()
    serializer_class = Zomato_Superuser_Notification_Serializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            try:
                ZomatoSuperuserNotification.objects.filter(seen=False).update(seen=True)
                serializer = self.serializer_class(self.get_queryset(), many=True)
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            except:
                return Response({"NO DATA": "No Data Found"}, status=status.HTTP_404_NOT_FOUND)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def retrieve(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            query = ZomatoSuperuserNotification.objects.get(id=self.kwargs["id"])
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
