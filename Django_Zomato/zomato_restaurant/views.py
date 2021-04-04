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

from .utils import Unique_Name
from zomato_admin.models import ZomatoSuperuserNotification, ZomatoAdmin


class ManageRestaurantViewSets(generics.ListAPIView):
    queryset = ZomatoRestaurant.objects.all().order_by('-created_at')
    filter_backends = [SearchFilter, ]
    search_fields = ['restaurant_name']
    serializer_class = ZomatoRestaurantSerializers

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        queryset = self.filter_queryset(queryset)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ManageRestaurantUpdateViewSets(generics.RetrieveUpdateAPIView):
    queryset = ZomatoRestaurant.objects.all().order_by('-created_at')
    serializer_class = ZomatoRestaurantUpdatedProfileSerializers

    def update(self, request, *args, **kwargs):
        allow_admin_update = False
        try:
            admin_query = ZomatoAdmin.objects.get(user=self.request.user)
            if admin_query.active:
                allow_admin_update = True
            else:
                allow_admin_update = False
        except:
            pass
        if self.request.user.is_superuser:
            try:
                instance = ZomatoRestaurant.objects.get(id=self.kwargs["id"])
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
            serializer = ZomatoRestaurantUpdatedProfileSerializers(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                if serializer.validated_data.get('active'):
                    ZomatoRestaurantNotification.restaurant_activated(self=self, restaurant_id=instance.restaurant_id,
                                                                      zomato_restaurant=instance,
                                                                      zomato_restaurant_name=instance.restaurant_name,
                                                                      email=instance.email, from_email=EMAIL_HOST_USER)
                    serializer.save(updated_at=datetime.now(), active=True)
                if not serializer.validated_data.get('active'):
                    ZomatoRestaurantNotification.restaurant_deactivated(self=self, restaurant_id=instance.restaurant_id,
                                                                        zomato_restaurant=instance,
                                                                        zomato_restaurant_name=instance.restaurant_name,
                                                                        email=instance.email,
                                                                        from_email=EMAIL_HOST_USER)
                    serializer.save(updated_at=datetime.now(), active=False)
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            else:
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        elif self.request.user.is_admin:
            print("here")
            if allow_admin_update:
                try:
                    instance = ZomatoRestaurant.objects.get(id=self.kwargs["id"])
                except ObjectDoesNotExist:
                    return Response({"DOES_NOT_EXIST": "Does not exist"}, status=400)
                serializer = ZomatoRestaurantUpdatedProfileSerializers(instance, data=self.request.data, partial=True)
                if serializer.is_valid(raise_exception=True):
                    if serializer.validated_data.get('active'):
                        ZomatoRestaurantNotification.restaurant_activated(self=self,
                                                                          restaurant_id=instance.restaurant_id,
                                                                          zomato_restaurant=instance,
                                                                          zomato_restaurant_name=instance.restaurant_name,
                                                                          email=instance.email,
                                                                          from_email=EMAIL_HOST_USER)
                        try:
                            admin_query = ZomatoAdmin.objects.get(user=self.request.user)
                            ZomatoSuperuserNotification.restaurant_activated(self=self, admin=admin_query,
                                                                             resturant_name=instance.restaurant_name,
                                                                             admin_name=admin_query.first_name,
                                                                             restaurant=instance,
                                                                             from_email=EMAIL_HOST_USER)
                        except:
                            pass
                        serializer.save(updated_at=datetime.now(), active=True)
                    if not serializer.validated_data.get('active'):
                        ZomatoRestaurantNotification.restaurant_deactivated(self=self,
                                                                            restaurant_id=instance.restaurant_id,
                                                                            zomato_restaurant=instance,
                                                                            zomato_restaurant_name=instance.restaurant_name,
                                                                            email=instance.email,
                                                                            from_email=EMAIL_HOST_USER)
                        try:
                            admin_query = ZomatoAdmin.objects.get(user=self.request.user)
                            ZomatoSuperuserNotification.restaurant_deactivated(self=self, admin=admin_query,
                                                                               resturant_name=instance.restaurant_name,
                                                                               admin_name=admin_query.first_name,
                                                                               restaurant=instance,
                                                                               from_email=EMAIL_HOST_USER)
                        except:
                            pass
                        serializer.save(updated_at=datetime.now(), active=False)
                    return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            else:
                return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def retrieve(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            try:
                instance = ZomatoRestaurant.objects.get(id=self.kwargs["id"])
                serializer = self.get_serializer(instance)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoRestaurantSignupViewsets(generics.CreateAPIView):
    queryset = ZomatoRestaurant.objects.all().order_by('-created_at')
    serializer_class = ZomatoRestaurantSignInSerializers

    def create(self, request, *args, **kwargs):
        username = Unique_Name(self=self)
        try:
            user = User.objects.create_user(username=username,
                                            first_name=self.request.data['restaurant_name'],
                                            password=self.request.data['password'],
                                            email=self.request.data['email'],
                                            is_zomato_restaurant=True)
        except IntegrityError:
            return Response({"USER_EXISTS": "User already exists with this phone number"},
                            status=status.HTTP_406_NOT_ACCEPTABLE)
        serializer = self.get_serializer(data=self.request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.save(user=user, active=False, restaurant_id=user)
            try:
                query = ZomatoRestaurant.objects.get(user=user)
                qrcode_img = qrcode.make(self.request.data['restaurant_name'] + "zomato_restaurant")
                canvas = Image.new('RGB', (290, 290), 'white')
                draw = ImageDraw.Draw(canvas)
                canvas.paste(qrcode_img)
                username = self.request.data['restaurant_name']
                fname = f'zomato_code-{username}' + '.png'
                buffer = BytesIO()
                canvas.save(buffer, 'PNG')
                query.qr_code.save(fname, File(buffer), save=True)
                canvas.close()
            except Exception as e:
                f = open('logs/zomato_restaurant/{}.txt'.format(self.request.data['restaurant_name']), 'w+')
                f.write("Failed to create QR code for  {}.".format(e))
                f.close()
            ZomatoRestaurantNotification.restaurant_register(self=self, zomato_restaurant=data,
                                                             zomato_restaurant_name=data.restaurant_name,
                                                             email=data.email, from_email=EMAIL_HOST_USER)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            f = open('logs/zomato_restaurant/{}.txt'.format(self.request.data['restaurant_name']), 'w+')
            f.write("Failed to create restaurant for {}.".format(self.request.data['restaurant_name']))
            f.close()
            return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)


class ZomatoRestaurantProfileViewsets(generics.ListAPIView, generics.UpdateAPIView):
    queryset = ZomatoRestaurant.objects.all()
    serializer_class = ZomatoRestaurantProfileSerializers

    def list(self, request, *args, **kwargs):
        print("Working")
        if self.request.user.is_zomato_restaurant:
            query = ZomatoRestaurant.objects.get(user=self.request.user)
            print(query)
            if query.active:
                serializer = self.get_serializer(query)
                return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
            elif not query.active:
                return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)

    def update(self, request, *args, **kwargs):
        if self.request.user.is_customer:
            try:
                instance = ZomatoRestaurant.objects.get(user=self.request.user)
            except ObjectDoesNotExist:
                return Response({"DOES_NOT_EXIST": "Does not exist"}, status=status.HTTP_404_NOT_FOUND)
            serializer = self.get_serializer(instance, data=self.request.data, partial=True)
            if serializer.is_valid(raise_exception=True):
                if serializer.validated_data.get('restaurant_name'):
                    user_query = User.objects.get(id=self.request.user.id)
                    user_query.username = serializer.validated_data.get('restaurant_name')
                    user_query.save()
                serializer.save(updated_at=datetime.now())
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)


class ZomatoRestaurantNotificationViewsets(generics.ListAPIView):
    queryset = ZomatoRestaurantNotification.objects.all()
    serializer_class = Zomato_Restaurant_Notification_Serializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_zomato_restaurant:
            restaurant_query = ZomatoRestaurant.objects.get(user=self.request.user)
            query = ZomatoRestaurantNotification.objects.get(zomato_restaurant=restaurant_query)
            query.seen = True
            query.save()
            serializer = self.get_serializer(query)
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response({"NO_ACCESS": "Access Denied"}, status=status.HTTP_401_UNAUTHORIZED)
