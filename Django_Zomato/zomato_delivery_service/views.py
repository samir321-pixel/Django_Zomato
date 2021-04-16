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

# Create your views here.
from .utils import Unique_Name, Unique_Password


class Zomato_Delivery_Service_SignUP_View(generics.CreateAPIView):
    queryset = Zomato_Delivery_Service.objects.all().order_by('-created_at')
    serializer_class = Zomato_Delivery_Service_SignUP_Serializers

    def create(self, request, *args, **kwargs):
        try:
            username = Unique_Name()
            password = Unique_Password()
            user = User.objects.create_user(username=username,
                                            last_name=self.request.data['last_name'],
                                            first_name=self.request.data['first_name'],
                                            password=password,
                                            email=self.request.data['email'],
                                            is_zomato_delivery_service=True)
        except IntegrityError:
            return Response({"USER_EXISTS": "User already exists with this phone number"},
                            status=status.HTTP_406_NOT_ACCEPTABLE)
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.save(user=user, active=False)
            try:
                query = Zomato_Delivery_Service.objects.get(user=user)
                qrcode_img = qrcode.make(self.request.data['first_name'] + "zomato_delivery_service")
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
                f = open('logs/zomato_delivery_service/{}.txt'.format(self.request.data['first_name']), 'w+')
                f.write("Failed to create QR code for  {}.".format(e))
                f.close()
            # ZomatoEmployeeNotification.employee_register(self=self, zomato_employee=data,
            #                                              zomato_employee_name=data.first_name,
            #                                              email=data.email, from_email=EMAIL_HOST_USER)
            return Response(serializer.data, status=201)
        else:
            f = open('logs/zomato_delivery_service/{}.txt'.format(self.request.data['first_name']), 'w+')
            f.write("Failed to create account for {}.".format(self.request.data['first_name']))
            f.close()
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
