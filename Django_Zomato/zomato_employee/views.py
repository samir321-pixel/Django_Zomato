from django.shortcuts import render
from .models import *
from .serializers import *
from datetime import datetime
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.filters import SearchFilter

from users.models import User


class ManageZomatoEmployeeViewSets(generics.ListAPIView):
    queryset = Zomato_Employee.objects.all().order_by('-created_at')
    serializer_class = ZomatoEmployeeSerializers

    def list(self, request, *args, **kwargs):
        if self.request.user.is_superuser or self.request.user.is_admin:
            serializer = self.get_serializer(self.get_queryset(), many=True)
            return Response(serializer.data, status=200)


class ManageZomatoEmployeeUpdateViewSets(generics.RetrieveUpdateAPIView):
    queryset = Zomato_Employee.objects.all().order_by('-created_at')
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
            return Response({"NO_ACCESS": "Access Denied"}, status=401)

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
            return Response({"NO_ACCESS": "Access Denied"}, status=401)
