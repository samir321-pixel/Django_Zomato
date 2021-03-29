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


class ManageZomatoEmployeeViewSets(generics.ListAPIView):
    queryset = ZomatoEmployee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=200)


class ManageZomatoEmployeeUpdateViewSets(generics.RetrieveUpdateAPIView):
    queryset = ZomatoEmployee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSerializers

    def destroy(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            try:
                instance = self.queryset.get(id=self.kwargs["id"])
                user_query = User.objects.get(id=instance.user.id)
                user_query.is_zomato_employee = False
                user_query.save()
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
            instance.delete()
            return Response({"Employee Deleted": "Access Granted"}, status=200)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            try:
                instance = self.queryset.get(id=self.kwargs["id"])
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                serializer.save(updated_at=datetime.now())
                return Response(serializer.data)
            else:
                return Response(serializer.errors, status=401)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoEmployeeSignup(generics.CreateAPIView):
    queryset = ZomatoEmployee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSignInSerializers

    def create(self, request, *args, **kwargs):
        try:
            user = User.objects.create_user(username=self.request.data['first_name'],
                                            last_name=self.request.data['last_name'],
                                            first_name=self.request.data['first_name'],
                                            password=self.request.data['password'],
                                            email=self.request.data['email'],
                                            is_zomato_employee=True, is_customer=False)
        except IntegrityError:
            return Response({"USER_EXISTS": "User already exists with this phone number"},
                            status=status.HTTP_406_NOT_ACCEPTABLE)
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.save(user=user, active=True)
            try:
                query = ZomatoEmployee.objects.get(user=user)
                qrcode_img = qrcode.make(self.request.data['first_name'] + "zomato_employee")
                canvas = Image.new('RGB', (290, 290), 'white')
                draw = ImageDraw.Draw(canvas)
                canvas.paste(qrcode_img)
                username = self.request.data['first_name']
                fname = f'zomato_code-{username}' + '.png'
                buffer = BytesIO()
                canvas.save(buffer, 'PNG')
                query.qr_code.save(fname, File(buffer), save=True)
                canvas.close()
            except Exception as e:
                f = open('logs/zomato_employee/{}.txt'.format(self.request.data['first_name']), 'w+')
                f.write("Failed to create QR code for  {}.".format(e))
                f.close()
            ZomatoEmployeeNotification.employee_register(self=self, zomato_employee=data,
                                                         zomato_employee_name=data.first_name,
                                                         email=data.email, from_email=EMAIL_HOST_USER)
            return Response(serializer.data, status=201)
        else:
            f = open('logs/zomato_employee/{}.txt'.format(self.request.data['first_name']), 'w+')
            f.write("Failed to create employee for {}.".format(self.request.data['first_name']))
            f.close()
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)


class ZomatoEmployeeProfile(generics.ListAPIView, generics.UpdateAPIView):
    queryset = ZomatoEmployee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeProfileSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_zomato_employee:
            query = ZomatoEmployee.objects.get(user=self.request.user)
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_zomato_employee:
            try:
                instance = ZomatoEmployee.objects.get(user=self.request.user)
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                if serializer.validated_data.get('first_name'):
                    user_query = User.objects.get(id=instance.user.id)
                    user_query.username = serializer.validated_data.get('first_name')
                    user_query.save()
                serializer.save()
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            else:
                f = open('logs/zomato_employee/{}.txt'.format(self.request.data['first_name']), 'w+')
                f.write("Failed to update employee data for {}.".format(self.request.data['first_name']))
                f.close()
                return Response(serializer.errors, status=status.HTTP_304_NOT_MODIFIED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoEmployeeNotificationViewsets(generics.ListAPIView):
    queryset = ZomatoEmployeeNotification.objects.all()
    serializer_class = Zomato_Employee_Notification_Serializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_zomato_employee:
            employee_query = ZomatoEmployee.objects.get(user=self.request.user)
            query = ZomatoEmployeeNotification.objects.get(zomato_employee=employee_query)
            query.seen = True
            query.save()
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
