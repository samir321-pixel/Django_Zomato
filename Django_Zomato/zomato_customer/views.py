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


class ManageCustomerViewSets(generics.ListAPIView):
    queryset = ZomatoCustomer.objects.all().order_by('-created_at')
    serializer_class = ZomatoCustomerSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoCustomerSignup(generics.CreateAPIView):
    queryset = ZomatoCustomer.objects.all().order_by('-created_at')
    serializer_class = ZomatoCustomerSignInSerializers

    def create(self, request, *args, **kwargs):
        try:
            user = User.objects.create_user(username=self.request.data['first_name'],
                                            last_name=self.request.data['last_name'],
                                            first_name=self.request.data['first_name'],
                                            password=self.request.data['password'],
                                            email=self.request.data['email'],
                                            is_customer=True)
        except IntegrityError:
            return Response({"USER_EXISTS": "User already exists with this phone number"},
                            status=status.HTTP_406_NOT_ACCEPTABLE)
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.save(user=user, active=True)
            try:
                query = ZomatoCustomer.objects.get(user=user)
                qrcode_img = qrcode.make(self.request.data['first_name'] + "zomato_customer")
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
                f = open('logs/zomato_customer/{}.txt'.format(self.request.data['first_name']), 'w+')
                f.write("Failed to create QR code for  {}.".format(e))
                f.close()
            ZomatoCustomerNotification.customer_register(self=self, zomato_customer=data,
                                                         zomato_customer_name=data.first_name,
                                                         email=data.email, from_email=EMAIL_HOST_USER)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            f = open('logs/zomato_customer/{}.txt'.format(self.request.data['first_name']), 'w+')
            f.write("Failed to create employee for {}.".format(self.request.data['first_name']))
            f.close()
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)


class ZomatoCustomerProfile(generics.ListAPIView, generics.UpdateAPIView):
    queryset = ZomatoCustomer.objects.all()
    serializer_class = ZomatoCustomerProfileSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_customer:
            query = ZomatoCustomer.objects.get(user=self.request.user)
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_customer:
            try:
                instance = ZomatoCustomer.objects.get(user=self.request.user)
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                if serializer.validated_data.get('first_name'):
                    user_query = User.objects.get(id=self.request.user.id)
                    user_query.username = serializer.validated_data.get('first_name')
                    user_query.save()
                serializer.save(updated_at=datetime.now())
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoCustomerNotificationViewsets(generics.ListAPIView):
    queryset = ZomatoCustomerNotification.objects.all()
    serializer_class = Zomato_Customer_Notification_Serializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_customer:
            customer_query = ZomatoCustomer.objects.get(user=self.request.user)
            query = ZomatoCustomerNotification.objects.get(zomato_customer=customer_query)
            query.seen = True
            query.save()
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
